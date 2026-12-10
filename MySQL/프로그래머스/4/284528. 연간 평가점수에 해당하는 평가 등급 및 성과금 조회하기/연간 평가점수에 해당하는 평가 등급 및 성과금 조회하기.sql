WITH EVAL AS (
    SELECT EMP_NO,
           CASE WHEN AVG(SCORE) >= 96 THEN 'S'
                WHEN AVG(SCORE) >= 90 THEN 'A'
                WHEN AVG(SCORE) >= 80 THEN 'B'
                ELSE 'C'
           END AS GRADE
    FROM HR_GRADE
    GROUP BY EMP_NO
)

SELECT E.EMP_NO,
       E.EMP_NAME,
       V.GRADE,
       E.SAL * CASE V.GRADE
                    WHEN 'S' THEN 0.20
                    WHEN 'A' THEN 0.15
                    WHEN 'B' THEN 0.10
                    ELSE 0
               END AS BONUS
FROM HR_EMPLOYEES E
JOIN EVAL V ON E.EMP_NO = V.EMP_NO
ORDER BY E.EMP_NO;