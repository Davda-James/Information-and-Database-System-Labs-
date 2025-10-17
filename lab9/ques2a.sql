WITH RECURSIVE paths AS (
  -- Base case: starting flights from 'A'
  SELECT 
    source, 
    destination, 
    ARRAY[source::text, destination::text] AS route
  FROM flightsa
  WHERE source = 'A'

  UNION ALL

  SELECT 
    p.source,
    f.destination,
    p.route || f.destination::text
  FROM paths p
  JOIN flightsa f ON p.destination = f.source
)
SELECT * FROM paths 
WHERE destination = 'E';
