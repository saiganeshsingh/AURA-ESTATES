-- Locality with highest average rent (JOIN

SELECT locality, avg_rent
FROM (
SELECT 'Whitefield' locality, AVG(rent) avg_rent FROM Whitefield
UNION ALL
SELECT 'Electronic City', AVG(rent) FROM Electronic_City
UNION ALL
SELECT 'Varthur', AVG(rent) FROM Varthur
UNION ALL
SELECT 'KR Puram', AVG(rent) FROM kr_puram
) t
ORDER BY avg_rent DESC
LIMIT 1;


-- Highest rent per square foot
SELECT locality,
AVG(rent/property_size) rent_per_sqft
FROM (
SELECT 'Whitefield' locality, rent, property_size FROM Whitefield
UNION ALL
SELECT 'Electronic City', rent, property_size FROM Electronic_City
UNION ALL
SELECT 'Varthur', rent, property_size FROM Varthur
UNION ALL
SELECT 'KR Puram', rent, property_size FROM kr_puram
) t
GROUP BY locality
ORDER BY rent_per_sqft DESC;


-- Lowest deposit-to-rent ratio

SELECT locality,
AVG(deposit/rent) ratio
FROM (
SELECT 'Whitefield' locality, deposit, rent FROM Whitefield
UNION ALL
SELECT 'Electronic City', deposit, rent FROM Electronic_City
UNION ALL
SELECT 'Varthur', deposit, rent FROM Varthur
UNION ALL
SELECT 'KR Puram', deposit, rent FROM kr_puram
) t
GROUP BY locality
ORDER BY ratio;


-- Best value locality (size/rent)
SELECT locality,
AVG(property_size/rent) value_score
FROM (
SELECT 'Whitefield' locality, property_size, rent FROM Whitefield
UNION ALL
SELECT 'Electronic City', property_size, rent FROM Electronic_City
UNION ALL
SELECT 'Varthur', property_size, rent FROM Varthur
UNION ALL
SELECT 'KR Puram', property_size, rent FROM kr_puram
) t
GROUP BY locality
ORDER BY value_score DESC;


-- Locality with most luxury properties

SELECT locality, COUNT(*) luxury_count
FROM (
SELECT 'Whitefield' locality, gym, swimming_pool, lift FROM Whitefield
UNION ALL
SELECT 'Electronic City', gym, swimming_pool, lift FROM Electronic_City
UNION ALL
SELECT 'Varthur', gym, swimming_pool, lift FROM Varthur
UNION ALL
SELECT 'KR Puram', gym, swimming_pool, lift FROM kr_puram
) t
WHERE gym=1 AND swimming_pool=1 AND lift=1
GROUP BY locality
ORDER BY luxury_count DESC;


-- Top 10 most expensive properties (Window Function)

SELECT *
FROM (
SELECT locality,rent,
ROW_NUMBER() OVER(ORDER BY rent DESC) rnk
FROM (
SELECT 'Whitefield' locality,rent FROM Whitefield
UNION ALL
SELECT 'Electronic City',rent FROM Electronic_City
UNION ALL
SELECT 'Varthur',rent FROM Varthur
UNION ALL
SELECT 'KR Puram',rent FROM kr_puram
) t
) x
WHERE rnk <=10;


-- Property type generating highest rent
SELECT type,
AVG(rent) avg_rent
FROM Whitefield
GROUP BY type
ORDER BY avg_rent DESC;

-- Furnishing impact on rent

SELECT furnishing,
AVG(rent) avg_rent
FROM Whitefield
GROUP BY furnishing;

-- Amenities impact

SELECT
AVG(CASE WHEN gym=1 THEN rent END) gym_rent,
AVG(CASE WHEN swimming_pool=1 THEN rent END) pool_rent,
AVG(CASE WHEN lift=1 THEN rent END) lift_rent,
AVG(CASE WHEN parking=1 THEN rent END) parking_rent
FROM Whitefield;


--  Floors commanding highest rent
SELECT floor,
AVG(rent) avg_rent
FROM Whitefield
GROUP BY floor
ORDER BY avg_rent DESC;


-- Property age vs rent

SELECT property_age,
AVG(rent) avg_rent
FROM Whitefield
GROUP BY property_age;

-- Largest average house size

SELECT locality,
AVG(property_size) avg_size
FROM (
SELECT 'Whitefield' locality,property_size FROM Whitefield
UNION ALL
SELECT 'Electronic City',property_size FROM Electronic_City
UNION ALL
SELECT 'Varthur',property_size FROM Varthur
UNION ALL
SELECT 'KR Puram',property_size FROM kr_puram
) t
GROUP BY locality
ORDER BY avg_size DESC;

--  Overpriced properties (Statistical SQL)

SELECT *
FROM Whitefield
WHERE rent >
(
SELECT AVG(rent)+STDDEV(rent)
FROM Whitefield
);

--  Undervalued properties
SELECT *
FROM Whitefield
WHERE property_size >
(SELECT AVG(property_size) FROM Whitefield)
AND rent <
(SELECT AVG(rent) FROM Whitefield);

-- Highest luxury amenity concentration
SELECT locality,
SUM(gym+swimming_pool+lift+parking) amenities
FROM (
SELECT 'Whitefield' locality,gym,swimming_pool,lift,parking FROM Whitefield
UNION ALL
SELECT 'Electronic City',gym,swimming_pool,lift,parking FROM Electronic_City
UNION ALL
SELECT 'Varthur',gym,swimming_pool,lift,parking FROM Varthur
UNION ALL
SELECT 'KR Puram',gym,swimming_pool,lift,parking FROM kr_puram
) t
GROUP BY locality
ORDER BY amenities DESC;

-- Rent percentile analysis
SELECT rent,
PERCENT_RANK() OVER(ORDER BY rent) percentile_rank
FROM Whitefield;


-- Top 5 biggest houses per locality (Window Partition)
SELECT *
FROM (
SELECT property_size,
ROW_NUMBER() OVER(ORDER BY property_size DESC) rnk
FROM Whitefield
) t
WHERE rnk<=5;

-- Building type highest rent

SELECT building_type,
AVG(rent) avg_rent
FROM Whitefield
GROUP BY building_type
ORDER BY avg_rent DESC;

--  Rent variation per locality
SELECT
round(STDDEV(rent),3) rent_variation
FROM Whitefield;

-- Amenity score vs rent
SELECT
(gym+swimming_pool+lift+parking) amenity_score,
AVG(rent)
FROM Whitefield
GROUP BY amenity_score;

-- Property density clusters

SELECT
ROUND(latitude,2) lat_zone,
ROUND(longitude,2) lon_zone,
COUNT(*) properties
FROM Whitefield
GROUP BY lat_zone,lon_zone
ORDER BY properties DESC;


-- High amenities but low rent

SELECT *
FROM Whitefield
WHERE (gym+swimming_pool+lift+parking)>=3
AND rent <
(SELECT AVG(rent) FROM Whitefield);


--  Investment potential ranking
SELECT *,
(property_size/rent) investment_score
FROM Whitefield
ORDER BY investment_score DESC;


--  Luxury properties in budget segment
SELECT *
FROM Whitefield
WHERE (gym+swimming_pool+lift+parking)>=3
AND rent<15000;

-- Furnished property share
SELECT locality,
SUM(CASE WHEN furnishing='Furnished' THEN 1 ELSE 0 END) furnished_count
FROM (
SELECT 'Whitefield' locality,furnishing FROM Whitefield
UNION ALL
SELECT 'Electronic City',furnishing FROM Electronic_City
UNION ALL
SELECT 'Varthur',furnishing FROM Varthur
UNION ALL
SELECT 'KR Puram',furnishing FROM kr_puram
) t
GROUP BY locality;

-- Affordability index
SELECT locality,
AVG(rent/property_size) affordability_index
FROM (
SELECT 'Whitefield' locality,rent,property_size FROM Whitefield
UNION ALL
SELECT 'Electronic City',rent,property_size FROM Electronic_City
UNION ALL
SELECT 'Varthur',rent,property_size FROM Varthur
UNION ALL
SELECT 'KR Puram',rent,property_size FROM kr_puram
) t
GROUP BY locality
ORDER BY affordability_index;


-- Moving average rent
SELECT rent,
AVG(rent) OVER(
ORDER BY rent
ROWS BETWEEN 5 PRECEDING AND CURRENT ROW
) moving_avg
FROM Whitefield;


--  Price segmentation

SELECT rent,
CASE
WHEN rent<10000 THEN 'Budget'
WHEN rent BETWEEN 10000 AND 20000 THEN 'Mid'
WHEN rent BETWEEN 20000 AND 40000 THEN 'Premium'
ELSE 'Luxury'
END price_segment
FROM Whitefield;

-- High demand property configuration
SELECT type,
COUNT(*) listings
FROM Whitefield
GROUP BY type
ORDER BY listings DESC;


-- Market competitiveness index


SELECT locality,
(AVG(rent)*(AVG(gym+swimming_pool+lift+parking)))/AVG(property_size)
competitiveness_index
FROM (
SELECT 'Whitefield' locality,rent,property_size,gym,swimming_pool,lift,parking FROM Whitefield
UNION ALL
SELECT 'Electronic City',rent,property_size,gym,swimming_pool,lift,parking FROM Electronic_City
UNION ALL
SELECT 'Varthur',rent,property_size,gym,swimming_pool,lift,parking FROM Varthur
UNION ALL
SELECT 'KR Puram',rent,property_size,gym,swimming_pool,lift,parking FROM kr_puram
) t
GROUP BY locality
ORDER BY competitiveness_index DESC;





