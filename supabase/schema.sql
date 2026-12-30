create table cards (
  id bigint generated always as identity primary key,
  created_at timestamptz not null default now(),
  thought text not null,
  perspective text not null default 'willingness',
  version text,
  model text not null,
  hook text not null,
  expanded text not null,
  practise text not null,
  closing text not null default '',
  input_tokens int,
  output_tokens int,
  cost_usd real
);

create table feedback (
  id bigint generated always as identity primary key,
  card_id bigint not null references cards(id) on delete cascade,
  created_at timestamptz not null default now(),
  overall smallint check (overall in (-1, 1)),
  hook smallint check (hook in (-1, 1)),
  expanded smallint check (expanded in (-1, 1)),
  practise smallint check (practise in (-1, 1)),
  closing smallint check (closing in (-1, 1)),
  comment text
);

alter table cards enable row level security;

alter table feedback enable row level security;

create policy "anyone can read cards" on cards
  for select to anon using (true);

create policy "anyone can add cards" on cards
  for insert to anon with check (true);

create policy "anyone can read feedback" on feedback
  for select to anon using (true);

create policy "anyone can add feedback" on feedback
  for insert to anon with check (true);

-- Existing database: run this once before deploying the second perspective.
-- alter table cards add column perspective text not null default 'willingness';

-- Existing database: run this once before saving cards with a version. Older cards keep an empty version.
-- alter table cards add column version text;
