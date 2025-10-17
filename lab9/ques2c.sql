WITH RECURSIVE paths AS (
  SELECT 
    source, 
    destination, 
    ARRAY[source::text, destination::text] AS route,  
    duration AS time,
    1 AS depth
  FROM flights
  WHERE source = 'A'
  UNION ALL
  SELECT 
    p.source, 
    f.destination, 
    p.route || f.destination::text, 
    p.time + f.duration AS time,  
    p.depth + 1
  FROM paths p
  JOIN flights f ON p.destination = f.source 
  where not f.destination = any (p.route) 
)
SELECT * FROM paths 
WHERE destination = 'E';