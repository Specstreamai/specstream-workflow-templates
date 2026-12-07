-- SpecStream Ready Lists DuckDB SQL Starter
-- Query 107,380,702+ verified CSV and Excel datasets directly via httpfs and JSON
INSTALL httpfs;
LOAD httpfs;

-- 1. Discover matching datasets keyless from the live SpecStream catalog API
SELECT
  r.title,
  r.family,
  r.url,
  r.markdown_url,
  r.buy_url
FROM (
  SELECT unnest(results) AS r
  FROM read_json_auto('https://specstream.ai/v1/data/lists/search?q=private+equity+funds&limit=10')
);

-- 2. Query any downloaded SpecStream verified CSV locally in milliseconds
-- SELECT * FROM read_csv_auto('specstream_verified_dataset.csv') LIMIT 25;
