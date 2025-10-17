WITH RECURSIVE paths AS (
  SELECT 
    source, 
    destination, 
    ARRAY[source::text, destination::text] AS route
  FROM flights
  WHERE source = 'A'

  UNION

  SELECT 
    p.source, 
    f.destination, 
    p.route || f.destination
  FROM paths p
  JOIN flights f ON p.destination = f.source
  WHERE NOT f.destination = ANY (p.route)
)
SELECT * FROM paths WHERE destination = 'E';
