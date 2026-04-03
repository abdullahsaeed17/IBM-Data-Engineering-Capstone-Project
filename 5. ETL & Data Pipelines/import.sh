psql -h <HOST> -U <USERNAME> -d <DATABASE> -p <PORT> -W << EOF
\copy sales_data(product_id, customer_id, quantity, timestamp) 
FROM 'sales.csv'
WITH (FORMAT csv, HEADER true, DELIMITER ',', QUOTE '"', ESCAPE '"', NULL '');
EOF

psql -h <HOST> -U <USERNAME> -d <DATABASE> -p <PORT> -W