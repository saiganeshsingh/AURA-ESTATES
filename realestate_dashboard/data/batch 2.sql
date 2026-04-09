-- Premium locality detection (highest average rent)

SELECT locality, avg_rent
FROM
(
SELECT 'Bellandur' locality, AVG(rent) avg_rent FROM Bellandur
UNION ALL
SELECT 'Brookefield', AVG(rent) FROM Brookefield
UNION ALL
SELECT 'Yelahanka', AVG(rent) FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura', AVG(rent) FROM Kaggadasapura
) x
ORDER BY avg_rent DESC;

-- True property value (rent per square foot)
SELECT locality,
AVG(rent/property_size) rent_per_sqft
FROM
(
SELECT 'Bellandur' locality, rent, property_size FROM Bellandur
UNION ALL
SELECT 'Brookefield', rent, property_size FROM Brookefield
UNION ALL
SELECT 'Yelahanka', rent, property_size FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura', rent, property_size FROM Kaggadasapura
) t
GROUP BY locality
ORDER BY rent_per_sqft DESC;


-- Locality with lowest deposit burden

SELECT locality,
AVG(deposit/rent) deposit_ratio
FROM
(
SELECT 'Bellandur' locality, deposit, rent FROM Bellandur
UNION ALL
SELECT 'Brookefield', deposit, rent FROM Brookefield
UNION ALL
SELECT 'Yelahanka', deposit, rent FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura', deposit, rent FROM Kaggadasapura
) t
GROUP BY locality
ORDER BY deposit_ratio;


-- Top 10 most expensive listings (Window function)

SELECT *
FROM
(
SELECT locality,rent,
ROW_NUMBER() OVER(ORDER BY rent DESC) rank_no
FROM
(
SELECT 'Bellandur' locality,rent FROM Bellandur
UNION ALL
SELECT 'Brookefield',rent FROM Brookefield
UNION ALL
SELECT 'Yelahanka',rent FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',rent FROM Kaggadasapura
) t
) ranked
WHERE rank_no<=10;

-- Luxury property concentration

SELECT locality,
COUNT(*) luxury_count
FROM
(
SELECT 'Bellandur' locality,gym,swimming_pool,lift FROM Bellandur
UNION ALL
SELECT 'Brookefield',gym,swimming_pool,lift FROM Brookefield
UNION ALL
SELECT 'Yelahanka',gym,swimming_pool,lift FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',gym,swimming_pool,lift FROM Kaggadasapura
) t
WHERE gym=1 AND swimming_pool=1 AND lift=1
GROUP BY locality
ORDER BY luxury_count DESC;



-- Amenity premium impact
SELECT
AVG(CASE WHEN gym=1 THEN rent END) gym_avg_rent,
AVG(CASE WHEN swimming_pool=1 THEN rent END) pool_avg_rent,
AVG(CASE WHEN lift=1 THEN rent END) lift_avg_rent,
AVG(CASE WHEN parking=1 THEN rent END) parking_avg_rent
FROM Bellandur;

-- Hidden deals (large size but cheap rent)
SELECT *
FROM Bellandur b
WHERE property_size >
(SELECT AVG(property_size) FROM Bellandur)
AND rent <
(SELECT AVG(rent) FROM Bellandur);


-- Amenity score vs rent
SELECT
(gym+swimming_pool+lift+parking) amenity_score,
AVG(rent) avg_rent
FROM Bellandur
GROUP BY amenity_score
ORDER BY amenity_score DESC;

-- Investment potential ranking (window function)
SELECT *,
(property_size/rent) investment_score,
RANK() OVER(ORDER BY property_size/rent DESC) investment_rank
FROM Bellandur;


-- Geo hotspot detection

SELECT
ROUND(latitude,2) lat_cluster,
ROUND(longitude,2) lon_cluster,
COUNT(*) listings
FROM Bellandur
GROUP BY lat_cluster, lon_cluster
ORDER BY listings DESC;

-- Price Anomaly Detection

-- Identify properties whose rent is far higher or lower than the market trend.
-- Query – detect overpriced listings
SELECT *
FROM (
    SELECT locality, rent, property_size,
           AVG(rent) OVER() market_avg,
           STDDEV(rent) OVER() market_std
    FROM (
        SELECT 'Bellandur' locality, rent, property_size FROM Bellandur
        UNION ALL
        SELECT 'Brookefield', rent, property_size FROM Brookefield
        UNION ALL
        SELECT 'Yelahanka', rent, property_size FROM Yelahanka
        UNION ALL
        SELECT 'Kaggadasapura', rent, property_size FROM Kaggadasapura
    ) t
) x
WHERE rent > market_avg + 2 * market_std;



-- Geo-Spatial Hotspot Detection

-- Find areas where many listings exist (high demand locations).

SELECT
ROUND(latitude,2) lat_zone,
ROUND(longitude,2) lon_zone,
COUNT(*) property_count,
AVG(rent) avg_rent
FROM
(
SELECT latitude, longitude, rent FROM Bellandur
UNION ALL
SELECT latitude, longitude, rent FROM Brookefield
UNION ALL
SELECT latitude, longitude, rent FROM Yelahanka
UNION ALL
SELECT latitude, longitude, rent FROM Kaggadasapura
) t
GROUP BY lat_zone, lon_zone
ORDER BY property_count DESC;


-- Dealer Recommendation Engine

/*Recommend properties to dealers based on best investment potential.

Formula example:

investment_score = property_size / rent*/


SELECT *,
(property_size / rent) investment_score,
RANK() OVER(ORDER BY property_size/rent DESC) investment_rank
FROM
(
SELECT 'Bellandur' locality, rent, property_size FROM Bellandur
UNION ALL
SELECT 'Brookefield', rent, property_size FROM Brookefield
UNION ALL
SELECT 'Yelahanka', rent, property_size FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura', rent, property_size FROM Kaggadasapura
) t
ORDER BY investment_score DESC
LIMIT 20;

-- Rental Demand Prediction

-- Estimate demand using listing frequency + amenities + rent percentile.

SELECT locality,
COUNT(*) listings,
AVG(rent) avg_rent,
AVG(gym + lift + swimming_pool + parking) amenity_score,
PERCENT_RANK() OVER(ORDER BY COUNT(*) DESC) demand_rank
FROM
(
SELECT 'Bellandur' locality, rent, gym, lift, swimming_pool, parking FROM Bellandur
UNION ALL
SELECT 'Brookefield', rent, gym, lift, swimming_pool, parking FROM Brookefield
UNION ALL
SELECT 'Yelahanka', rent, gym, lift, swimming_pool, parking FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura', rent, gym, lift, swimming_pool, parking FROM Kaggadasapura
) t
GROUP BY locality;


-- Market Gap Analysis

-- Detect missing market segments (example: luxury amenities but low supply).

SELECT locality,
SUM(CASE WHEN gym=1 AND swimming_pool=1 THEN 1 ELSE 0 END) luxury_supply,
COUNT(*) total_properties,
ROUND(
SUM(CASE WHEN gym=1 AND swimming_pool=1 THEN 1 ELSE 0 END)/COUNT(*)*100,2
) luxury_percentage
FROM
(
SELECT 'Bellandur' locality, gym, swimming_pool FROM Bellandur
UNION ALL
SELECT 'Brookefield', gym, swimming_pool FROM Brookefield
UNION ALL
SELECT 'Yelahanka', gym, swimming_pool FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura', gym, swimming_pool FROM Kaggadasapura
) t
GROUP BY locality
ORDER BY luxury_percentage;


-- Tenant Affordability Scoring Algorithm (SQL Only)

/*Goal
Identify properties affordable for average tenants.

Typical rule:

affordability = rent / property_size

Lower score → more affordable*/


SELECT locality,
       rent,
       property_size,
       ROUND(rent/property_size,2) affordability_score,
       CASE
           WHEN rent/property_size < 10 THEN 'Highly Affordable'
           WHEN rent/property_size BETWEEN 10 AND 20 THEN 'Moderate'
           ELSE 'Expensive'
       END affordability_segment
FROM
(
SELECT 'Bellandur' locality,rent,property_size FROM Bellandur
UNION ALL
SELECT 'Brookefield',rent,property_size FROM Brookefield
UNION ALL
SELECT 'Yelahanka',rent,property_size FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',rent,property_size FROM Kaggadasapura
) t
ORDER BY affordability_score;


-- Dynamic Rent Pricing Model

/*Adjust rent based on amenities and property size.

Amenity weight model:

gym + pool + lift + parking*/


SELECT locality,
       rent,
       property_size,
       (gym + swimming_pool + lift + parking) amenity_score,
       ROUND(
            rent * (1 + (gym + swimming_pool + lift + parking)/10),2
       ) recommended_rent
FROM
(
SELECT 'Bellandur' locality,rent,property_size,gym,swimming_pool,lift,parking FROM Bellandur
UNION ALL
SELECT 'Brookefield',rent,property_size,gym,swimming_pool,lift,parking FROM Brookefield
UNION ALL
SELECT 'Yelahanka',rent,property_size,gym,swimming_pool,lift,parking FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',rent,property_size,gym,swimming_pool,lift,parking FROM Kaggadasapura
) t;


-- Property Recommendation System

-- Recommend top properties using multi-factor scoring:

-- score =(property_size / rent)+ amenities


SELECT *,
       (property_size/rent) +
       (gym + swimming_pool + lift + parking) recommendation_score,
       RANK() OVER(
           ORDER BY (property_size/rent) +
           (gym + swimming_pool + lift + parking) DESC
       ) recommendation_rank
FROM
(
SELECT 'Bellandur' locality,rent,property_size,gym,swimming_pool,lift,parking FROM Bellandur
UNION ALL
SELECT 'Brookefield',rent,property_size,gym,swimming_pool,lift,parking FROM Brookefield
UNION ALL
SELECT 'Yelahanka',rent,property_size,gym,swimming_pool,lift,parking FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',rent,property_size,gym,swimming_pool,lift,parking FROM Kaggadasapura
) t
ORDER BY recommendation_score DESC
LIMIT 20;


-- Real Estate Investment Heatmap

-- Detect investment hotspots using geo clustering.

SELECT
ROUND(latitude,2) lat_cluster,
ROUND(longitude,2) lon_cluster,
COUNT(*) property_count,
AVG(rent/property_size) avg_price_density
FROM
(
SELECT latitude,longitude,rent,property_size FROM Bellandur
UNION ALL
SELECT latitude,longitude,rent,property_size FROM Brookefield
UNION ALL
SELECT latitude,longitude,rent,property_size FROM Yelahanka
UNION ALL
SELECT latitude,longitude,rent,property_size FROM Kaggadasapura
) t
GROUP BY lat_cluster,lon_cluster
ORDER BY property_count DESC;


-- Neighborhood Growth Prediction

/*Detect areas where rent growth potential is high.

Logic: growth potential =low current rent+ high amenities+ high listing density*/



SELECT locality,
       AVG(rent) avg_rent,
       AVG(gym + swimming_pool + lift + parking) amenity_index,
       COUNT(*) listings,
       ROUND(
           (AVG(gym + swimming_pool + lift + parking) * COUNT(*)) /
           AVG(rent)
       ,2) growth_score
FROM
(
SELECT 'Bellandur' locality,rent,gym,swimming_pool,lift,parking FROM Bellandur
UNION ALL
SELECT 'Brookefield',rent,gym,swimming_pool,lift,parking FROM Brookefield
UNION ALL
SELECT 'Yelahanka',rent,gym,swimming_pool,lift,parking FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',rent,gym,swimming_pool,lift,parking FROM Kaggadasapura
) t
GROUP BY locality
ORDER BY growth_score DESC;



-- Dynamic Rental Demand Forecasting

/*Goal
Predict future rental demand using:

listing density

amenities

rent trend

Higher demand score → high future rental demand*/

SELECT locality,
       COUNT(*) listings,
       AVG(rent) avg_rent,
       AVG(gym + swimming_pool + lift + parking) amenity_score,
       STDDEV(rent) rent_volatility,
       ROUND(
            (COUNT(*) * AVG(gym + swimming_pool + lift + parking)) /
            (AVG(rent) + STDDEV(rent))
       ,2) demand_forecast_score
FROM
(
SELECT 'Bellandur' locality,rent,gym,swimming_pool,lift,parking FROM Bellandur
UNION ALL
SELECT 'Brookefield',rent,gym,swimming_pool,lift,parking FROM Brookefield
UNION ALL
SELECT 'Yelahanka',rent,gym,swimming_pool,lift,parking FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',rent,gym,swimming_pool,lift,parking FROM Kaggadasapura
) t
GROUP BY locality
ORDER BY demand_forecast_score DESC;


-- Tenant Churn Prediction

/*Goal
Detect properties likely to experience tenant turnover.

Indicators:

high rent

low amenities

older properties*/

SELECT *,
       ROUND(
           (rent / property_size) +
           (property_age/10) -
           (gym + swimming_pool + lift + parking)
       ,2) churn_risk_score,
       CASE
           WHEN (rent/property_size) > 25 THEN 'High Risk'
           WHEN (rent/property_size) BETWEEN 15 AND 25 THEN 'Medium Risk'
           ELSE 'Low Risk'
       END churn_category
FROM
(
SELECT 'Bellandur' locality,rent,property_size,property_age,gym,swimming_pool,lift,parking FROM Bellandur
UNION ALL
SELECT 'Brookefield',rent,property_size,property_age,gym,swimming_pool,lift,parking FROM Brookefield
UNION ALL
SELECT 'Yelahanka',rent,property_size,property_age,gym,swimming_pool,lift,parking FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',rent,property_size,property_age,gym,swimming_pool,lift,parking FROM Kaggadasapura
) t
ORDER BY churn_risk_score DESC;


-- Price Elasticity Analysis

/*Goal
Understand how sensitive demand is to rent changes.

Elasticity indicator:

price_elasticity = rent / property_size vs listing frequency*/


SELECT locality,
       AVG(rent/property_size) price_per_sqft,
       COUNT(*) listings,
       ROUND(
           COUNT(*) / AVG(rent/property_size)
       ,2) elasticity_index
FROM
(
SELECT 'Bellandur' locality,rent,property_size FROM Bellandur
UNION ALL
SELECT 'Brookefield',rent,property_size FROM Brookefield
UNION ALL
SELECT 'Yelahanka',rent,property_size FROM Yelahanka
UNION ALL
SELECT 'Kaggadasapura',rent,property_size FROM Kaggadasapura
) t
GROUP BY locality
ORDER BY elasticity_index DESC;


-- Rent Comparison Between Localities

-- Compare average rent of Bellandur vs Brookefield.

SELECT 
AVG(b.rent) bellandur_avg_rent,
AVG(br.rent) brookefield_avg_rent
FROM Bellandur b
JOIN Brookefield br
ON b.type = br.type;


-- Property Size Comparison Across Areas
SELECT 
b.type,
AVG(b.property_size) bellandur_size,
AVG(br.property_size) brookefield_size,
AVG(y.property_size) yelahanka_size,
AVG(k.property_size) kaggadasapura_size
FROM Bellandur b
JOIN Brookefield br ON b.type = br.type
JOIN Yelahanka y ON b.type = y.type
JOIN Kaggadasapura k ON b.type = k.type
GROUP BY b.type;

--  Amenity Availability Comparison
SELECT 
b.type,
AVG(b.gym) bellandur_gym,
AVG(br.gym) brookefield_gym,
AVG(y.gym) yelahanka_gym,
AVG(k.gym) kaggadasapura_gym
FROM Bellandur b
JOIN Brookefield br ON b.type = br.type
JOIN Yelahanka y ON b.type = y.type
JOIN Kaggadasapura k ON b.type = k.type
GROUP BY b.type;


-- Detect Localities with Higher Rent but Same Amenities
SELECT 
b.type,
AVG(b.rent) bellandur_rent,
AVG(br.rent) brookefield_rent
FROM Bellandur b
JOIN Brookefield br
ON b.type = br.type
AND b.gym = br.gym
AND b.swimming_pool = br.swimming_pool
GROUP BY b.type;

--  Cheapest Locality for Each Property Type
SELECT type,
MIN(avg_rent) cheapest_rent
FROM
(
SELECT type, AVG(rent) avg_rent FROM Bellandur GROUP BY type
UNION ALL
SELECT type, AVG(rent) FROM Brookefield GROUP BY type
UNION ALL
SELECT type, AVG(rent) FROM Yelahanka GROUP BY type
UNION ALL
SELECT type, AVG(rent) FROM Kaggadasapura GROUP BY type
) x
GROUP BY type;


-- Same Property Type but Highest ROI Location
SELECT 
b.type,
AVG(b.property_size/b.rent) bellandur_roi,
AVG(br.property_size/br.rent) brookefield_roi
FROM Bellandur b
JOIN Brookefield br
ON b.type = br.type
GROUP BY b.type;


-- Property Age Impact Across Localities
SELECT 
b.property_age,
AVG(b.rent) bellandur_rent,
AVG(br.rent) brookefield_rent
FROM Bellandur b
JOIN Brookefield br
ON b.property_age = br.property_age
GROUP BY b.property_age;


-- Top Property Types With Highest Rent Difference
SELECT 
b.type,
AVG(b.rent) - AVG(br.rent) rent_difference
FROM Bellandur b
JOIN Brookefield br
ON b.type = br.type
GROUP BY b.type
ORDER BY rent_difference DESC;


-- Cross Locality Demand Ranking (Window Function + JOIN)
SELECT 
b.type,
AVG(b.rent) bellandur_rent,
RANK() OVER(ORDER BY AVG(b.rent) DESC) rent_rank
FROM Bellandur b
JOIN Brookefield br
ON b.type = br.type
GROUP BY b.type;


-- Find Luxury Listings Present in All Localities
SELECT b.type
FROM Bellandur b
JOIN Brookefield br ON b.type = br.type
JOIN Yelahanka y ON b.type = y.type
JOIN Kaggadasapura k ON b.type = k.type
WHERE b.gym = 1 AND br.gym = 1 AND y.gym = 1 AND k.gym = 1
GROUP BY b.type;

--  Price Volatility Comparison
SELECT 
round(STDDEV(b.rent)) bellandur_volatility,
round(STDDEV(br.rent)) brookefield_volatility
FROM Bellandur b
JOIN Brookefield br
ON b.type = br.type;

