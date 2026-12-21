create extension if not exists pg_cron
with
  schema pg_catalog;

alter table public.shopping_items
add column if not exists completed_at timestamptz;

update public.shopping_items
set
  completed_at = coalesce(updated_at, created_at, now())
where
  completed = true
  and completed_at is null;

create or replace function public.set_shopping_item_completed_at () returns trigger language plpgsql as $$
begin
  if tg_op = 'INSERT' then
    new.completed_at = case when new.completed then now() else null end;
  elsif new.completed then
    if old.completed and old.completed_at is not null then
      new.completed_at = old.completed_at;
    else
      new.completed_at = now();
    end if;
  else
    new.completed_at = null;
  end if;
  return new;
end;
$$;

drop trigger if exists shopping_items_set_completed_at on public.shopping_items;

create trigger shopping_items_set_completed_at
before insert or update of completed on public.shopping_items for each row
execute function public.set_shopping_item_completed_at ();

create index if not exists idx_shopping_items_completed_at on public.shopping_items (completed_at)
where
  completed = true;

create or replace function public.delete_old_completed_shopping_items () returns void language sql security definer
set
  search_path = '' as $$
  delete from public.shopping_items
  where completed = true
    and completed_at is not null
    and completed_at < now() - interval '7 days';
$$;

revoke all on function public.delete_old_completed_shopping_items ()
from
  public,
  anon,
  authenticated;

grant
execute on function public.delete_old_completed_shopping_items () to postgres,
service_role;

do $$
begin
  if exists (
    select 1 from cron.job
    where jobname = 'delete-old-completed-shopping-items'
  ) then
    perform cron.unschedule('delete-old-completed-shopping-items');
  end if;

  perform cron.schedule(
    'delete-old-completed-shopping-items',
    '0 * * * *',
    'select public.delete_old_completed_shopping_items();'
  );
end;
$$;
