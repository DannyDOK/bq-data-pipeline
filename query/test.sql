SELECT
  PARSE_DATE('%Y%m%d', date) AS date,
  clientId,
  geoNetwork.country,
  rcm.name,
  COUNT(DISTINCT fullVisitorId||visitId) AS sessions
FROM
  `sameple_project.dataset.ga_sessions_*` AS sessions
INNER JOIN
  digital.reporting_regioncodemapping rcm
ON
  rcm.name = geoNetwork.country --region mapping TABLE BY SP
WHERE
  sessions._TABLE_SUFFIX '%DATEPARAM%'
GROUP BY
  1,
  2,
  3,
  4
HAVING
  MAX(totals.newVisits) = 1