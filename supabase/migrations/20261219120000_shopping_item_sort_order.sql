alter table public.shopping_items
add column if not exists sort_order integer;

create index if not exists idx_shopping_items_sort_order on public.shopping_items (household_id, sort_order);
