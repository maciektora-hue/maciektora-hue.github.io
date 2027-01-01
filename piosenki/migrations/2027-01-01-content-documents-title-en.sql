-- Angielski tytuł całego dokumentu obok polskiego document_title.
-- Wykonane w Supabase 2027-01-01 jako migracja content_documents_add_title_en, razem z tytułami 57 dokumentów.
-- Same tytuły są w SQL i tam je poprawiaj.

ALTER TABLE public.content_documents
  ADD COLUMN document_title_en text
  CHECK (document_title_en IS NULL OR length(trim(document_title_en)) > 0);

COMMENT ON COLUMN public.content_documents.document_title_en
  IS 'Angielski tytuł dokumentu. Tytuł polski: document_title.';
