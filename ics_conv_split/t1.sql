SELECT t.is_check_session,
       t.reply_type_new,
       COUNT(1) AS n
FROM ba_phx.phx_dim_message_session t
WHERE t.dt = '20261208'
GROUP BY 1,2
ORDER BY 1,2
