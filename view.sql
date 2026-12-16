CREATE VIEW mainview AS (
    SELECT
    pathname, LENGTH(subtitles) AS subtitle_length, duration_ms,
    (LENGTH(subtitles)::numeric / duration_ms) * 1000 AS token_density
    FROM item
);
    
