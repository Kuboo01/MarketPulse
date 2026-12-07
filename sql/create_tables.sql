-- Create the stocks table
create table stocks
(
    id           integer generated always as identity
        primary key,
    symbol       varchar(20) not null
        unique,
    company_name varchar(255),
    sector       varchar(100),
    industry     varchar(150),
    exchange     varchar(50),
    currency     varchar(10)
);

-- Create the stock_prices table
create table stock_prices
(
    id       bigint generated always as identity
        primary key,
    stock_id integer not null
        constraint fk_stock
            references stocks
            on delete restrict,
    date     date    not null,
    open     numeric(12, 4),
    high     numeric(12, 4),
    low      numeric(12, 4),
    close    numeric(12, 4),
    volume   bigint,
    vwap     numeric(12, 4),
    constraint unique_stock_date
        unique (stock_id, date)
);

-- Create the data_import_logs table
create table data_import_logs
(
    id              bigint generated always as identity
        primary key,
    stock_id        integer                                            not null
        constraint fk_import_stock
            references stocks
            on delete restrict,
    provider        varchar(50)                                        not null,
    imported_at     timestamp with time zone default CURRENT_TIMESTAMP not null,
    status          varchar(20)                                        not null
    constraint check_import_status
        check (status IN ('SUCCESS', 'PARTIAL', 'FAILED')),
    http_status     integer,
    valid_records   integer                  default 0                 not null,
    invalid_records integer                  default 0                 not null,
    error_message   text
);