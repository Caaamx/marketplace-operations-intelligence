# Data Dictionary

## customers

**Archivo:** `olist_customers_dataset.csv`

| Campo                    | Descripción                                           |
| ------------------------ | ----------------------------------------------------- |
| customer_id              | Identificador único asociado a una orden.             |
| customer_unique_id       | Identificador único del cliente.                      |
| customer_zip_code_prefix | Primeros cinco dígitos del código postal del cliente. |
| customer_city            | Ciudad del cliente.                                   |
| customer_state           | Estado del cliente.                                   |

---

## geolocation

**Archivo:** `olist_geolocation_dataset.csv`

| Campo                       | Descripción                               |
| --------------------------- | ----------------------------------------- |
| geolocation_zip_code_prefix | Primeros cinco dígitos del código postal. |
| geolocation_lat             | Latitud.                                  |
| geolocation_lng             | Longitud.                                 |
| geolocation_city            | Nombre de la ciudad.                      |
| geolocation_state           | Estado.                                   |

---

## order_items

**Archivo:** `olist_order_items_dataset.csv`

| Campo               | Descripción                                                                 |
| ------------------- | --------------------------------------------------------------------------- |
| order_id            | Identificador único de la orden.                                            |
| order_item_id       | Número secuencial que identifica cada ítem dentro de una misma orden.       |
| product_id          | Identificador único del producto.                                           |
| seller_id           | Identificador único del vendedor.                                           |
| shipping_limit_date | Fecha límite para que el vendedor entregue el pedido al operador logístico. |
| price               | Precio del producto.                                                        |
| freight_value       | Valor del envío asociado al ítem.                                           |

---

## order_payments

**Archivo:** `olist_order_payments_dataset.csv`

| Campo                | Descripción                                     |
| -------------------- | ----------------------------------------------- |
| order_id             | Identificador único de la orden.                |
| payment_sequential   | Secuencia de pagos asociados a una misma orden. |
| payment_type         | Método de pago utilizado por el cliente.        |
| payment_installments | Número de cuotas seleccionadas.                 |
| payment_value        | Valor de la transacción.                        |

---

## order_reviews

**Archivo:** `olist_order_reviews_dataset.csv`

| Campo                   | Descripción                                                  |
| ----------------------- | ------------------------------------------------------------ |
| review_id               | Identificador único de la reseña.                            |
| order_id                | Identificador único de la orden.                             |
| review_score            | Calificación otorgada por el cliente en una escala de 1 a 5. |
| review_comment_title    | Título del comentario de la reseña.                          |
| review_comment_message  | Mensaje de la reseña.                                        |
| review_creation_date    | Fecha de creación de la encuesta de satisfacción.            |
| review_answer_timestamp | Fecha y hora de respuesta de la encuesta.                    |

---

## orders

**Archivo:** `olist_orders_dataset.csv`

| Campo                         | Descripción                                                |
| ----------------------------- | ---------------------------------------------------------- |
| order_id                      | Identificador único de la orden.                           |
| customer_id                   | Identificador del cliente asociado a la orden.             |
| order_status                  | Estado de la orden (delivered, shipped, canceled, etc.).   |
| order_purchase_timestamp      | Fecha y hora de compra.                                    |
| order_approved_at             | Fecha y hora de aprobación del pago.                       |
| order_delivered_carrier_date  | Fecha en que la orden fue entregada al operador logístico. |
| order_delivered_customer_date | Fecha real de entrega al cliente.                          |
| order_estimated_delivery_date | Fecha estimada de entrega informada al cliente.            |

---

## products

**Archivo:** `olist_products_dataset.csv`

| Campo                      | Descripción                                          |
| -------------------------- | ---------------------------------------------------- |
| product_id                 | Identificador único del producto.                    |
| product_category_name      | Categoría principal del producto en portugués.       |
| product_name_lenght        | Número de caracteres del nombre del producto.        |
| product_description_lenght | Número de caracteres de la descripción del producto. |
| product_photos_qty         | Cantidad de fotografías publicadas del producto.     |
| product_weight_g           | Peso del producto en gramos.                         |
| product_length_cm          | Largo del producto en centímetros.                   |
| product_height_cm          | Alto del producto en centímetros.                    |
| product_width_cm           | Ancho del producto en centímetros.                   |

---

## sellers

**Archivo:** `olist_sellers_dataset.csv`

| Campo                  | Descripción                                            |
| ---------------------- | ------------------------------------------------------ |
| seller_id              | Identificador único del vendedor.                      |
| seller_zip_code_prefix | Primeros cinco dígitos del código postal del vendedor. |
| seller_city            | Ciudad del vendedor.                                   |
| seller_state           | Estado del vendedor.                                   |

---

## product_category_name_translation

**Archivo:** `product_category_name_translation.csv`

| Campo                         | Descripción                          |
| ----------------------------- | ------------------------------------ |
| product_category_name         | Nombre de la categoría en portugués. |
| product_category_name_english | Nombre de la categoría en inglés.    |
