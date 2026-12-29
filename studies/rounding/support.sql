-- Choose an inclusion-minimal proof of least size and then earliest indices.
WITH possibilities AS (
 SELECT v.g,v.m,v.near,v.answer,v.pair,k.m proof,
        CASE WHEN v.near=1 AND (wide.answer<>k.answer OR wide.pair IS NOT k.pair) THEN 1 ELSE 0 END needs_near,
        row_number() OVER (PARTITION BY v.g,v.m,v.near ORDER BY s.cost,k.m DESC) AS rn
 FROM checked v
 JOIN checked k ON k.g=v.g AND (k.m & v.m)=k.m AND k.near=v.near AND k.answer=v.answer AND k.pair IS v.pair
 JOIN stage s ON s.g=k.g AND s.m=k.m AND s.near=k.near
 JOIN checked wide ON wide.g=k.g AND wide.m=k.m AND wide.near=0
 WHERE v.answer<>'hold'
)
SELECT g,m,near,answer,pair,proof,needs_near FROM possibilities WHERE rn=1
UNION ALL SELECT g,m,near,answer,pair,NULL,NULL FROM checked WHERE answer='hold'
ORDER BY 1,2,3;
