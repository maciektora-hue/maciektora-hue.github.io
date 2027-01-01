-- Sutra Serca: schemat skopiowany 1:1 z projektu hue-nexus-sql (stan 2027-01-01).
-- Cel: Supabase maciekGithubHue, ref uogsyhvkzirprxedurrh. Kopia na polecenie Maćka z 2027-01-01.
-- Różnica wobec źródła: bez dostępu dla anon i authenticated, bo czyta wyłącznie API piosenki-api.

create table public.sanskrit_sources (
  slug text primary key check (slug ~ '^[a-z0-9]+(?:-[a-z0-9]+)*$'),
  name text not null,
  url text,
  citation text not null
);

create table public.sanskrit_texts (
  slug text primary key check (slug ~ '^[a-z0-9]+(?:-[a-z0-9]+)*$'),
  title_pl text not null,
  title_sanskrit text,
  description_pl text not null,
  is_published boolean not null default false
);

create table public.sanskrit_text_versions (
  text_slug text not null references public.sanskrit_texts(slug) on delete cascade,
  code text not null check (code ~ '^[a-z0-9_]+$'),
  label_pl text not null,
  language_tag text not null,
  layer text not null check (layer in ('source', 'phonetic', 'translation')),
  display_order smallint not null check (display_order > 0),
  primary key (text_slug, code),
  unique (text_slug, display_order)
);

create table public.sanskrit_text_version_sources (
  text_slug text not null,
  version_code text not null,
  source_slug text not null references public.sanskrit_sources(slug),
  role text not null,
  primary key (text_slug, version_code, source_slug),
  foreign key (text_slug, version_code)
    references public.sanskrit_text_versions(text_slug, code) on delete cascade
);

create table public.sanskrit_text_segments (
  text_slug text not null references public.sanskrit_texts(slug) on delete cascade,
  ordinal smallint not null check (ordinal > 0),
  slug text not null check (slug ~ '^[a-z0-9]+(?:-[a-z0-9]+)*$'),
  heading_pl text not null,
  scope text not null check (scope in ('common', 'extra')),
  scope_label_pl text not null,
  note_pl text,
  primary key (text_slug, ordinal),
  unique (text_slug, slug)
);

create table public.sanskrit_segment_readings (
  text_slug text not null,
  segment_ordinal smallint not null,
  version_code text not null,
  content text,
  is_absent boolean not null default false,
  primary key (text_slug, segment_ordinal, version_code),
  foreign key (text_slug, segment_ordinal)
    references public.sanskrit_text_segments(text_slug, ordinal) on delete cascade,
  foreign key (text_slug, version_code)
    references public.sanskrit_text_versions(text_slug, code) on delete cascade,
  check ((is_absent and content is null) or (not is_absent and content is not null))
);

create table public.sanskrit_segment_assets (
  text_slug text not null,
  segment_ordinal smallint not null,
  asset_order smallint not null check (asset_order > 0),
  kind text not null check (kind = 'source_strip'),
  asset_path text not null,
  alt_text_pl text not null,
  source_slug text not null references public.sanskrit_sources(slug),
  primary key (text_slug, segment_ordinal, asset_order),
  foreign key (text_slug, segment_ordinal)
    references public.sanskrit_text_segments(text_slug, ordinal) on delete cascade
);

create table public.tibetan_lines (
  text_slug text not null,
  segment_ordinal smallint not null,
  line_code text not null check (line_code ~ '^[a-z0-9]+(?:-[a-z0-9]+)*$'),
  label_pl text not null,
  display_order smallint not null check (display_order > 0),
  source_slug text not null references public.sanskrit_sources(slug),
  source_page smallint,
  source_line smallint,
  prefix text not null default '',
  tibetan_text text,
  transliteration_pl text,
  primary key (text_slug, segment_ordinal, line_code),
  unique (text_slug, segment_ordinal, display_order),
  foreign key (text_slug, segment_ordinal)
    references public.sanskrit_text_segments(text_slug, ordinal) on delete cascade
);

create table public.tibetan_syllables (
  text_slug text not null,
  segment_ordinal smallint not null,
  line_code text not null,
  ordinal smallint not null check (ordinal > 0),
  glyph text not null check (char_length(glyph) between 1 and 24),
  separator_after text not null default '་' check (char_length(separator_after) <= 16),
  transliteration_pl text,
  note_pl text,
  primary key (text_slug, segment_ordinal, line_code, ordinal),
  foreign key (text_slug, segment_ordinal, line_code)
    references public.tibetan_lines(text_slug, segment_ordinal, line_code) on delete cascade
);

create index sanskrit_segment_readings_version_idx
  on public.sanskrit_segment_readings (text_slug, version_code, segment_ordinal);
create index sanskrit_segment_assets_source_slug_idx on public.sanskrit_segment_assets (source_slug);
create index sanskrit_text_version_sources_source_slug_idx on public.sanskrit_text_version_sources (source_slug);
create index tibetan_lines_source_idx on public.tibetan_lines (source_slug);

alter table public.sanskrit_sources enable row level security;
alter table public.sanskrit_texts enable row level security;
alter table public.sanskrit_text_versions enable row level security;
alter table public.sanskrit_text_version_sources enable row level security;
alter table public.sanskrit_text_segments enable row level security;
alter table public.sanskrit_segment_readings enable row level security;
alter table public.sanskrit_segment_assets enable row level security;
alter table public.tibetan_lines enable row level security;
alter table public.tibetan_syllables enable row level security;

revoke all privileges on table
  public.sanskrit_sources, public.sanskrit_texts, public.sanskrit_text_versions,
  public.sanskrit_text_version_sources, public.sanskrit_text_segments,
  public.sanskrit_segment_readings, public.sanskrit_segment_assets,
  public.tibetan_lines, public.tibetan_syllables
  from public, anon, authenticated;
