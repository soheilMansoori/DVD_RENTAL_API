# DVD Rental API – Full Endpoint List

## System

| Method | Endpoint  | Description         |
| ------ | --------- | ------------------- |
| GET    | `/`       | Welcome message     |
| GET    | `/health` | Server health check |

---

## Actors

| Method | Endpoint                   | Description                       |
| ------ | -------------------------- | --------------------------------- |
| GET    | `/actors`                  | List actors (paginated + filters) |
| POST   | `/actors`                  | Create actor                      |
| GET    | `/actors/{actor_id}`       | Get actor by id                   |
| PUT    | `/actors/{actor_id}`       | Full update actor                 |
| PATCH  | `/actors/{actor_id}`       | Partial update actor              |
| DELETE | `/actors/{actor_id}`       | Delete actor                      |
| GET    | `/actors/{actor_id}/films` | Films of an actor                 |

---

## Categories

| Method | Endpoint                          | Description         |
| ------ | --------------------------------- | ------------------- |
| GET    | `/categories`                     | List categories     |
| POST   | `/categories`                     | Create category     |
| GET    | `/categories/{category_id}`       | Get category by id  |
| DELETE | `/categories/{category_id}`       | Delete category     |
| GET    | `/categories/{category_id}/films` | Films of a category |

---

## Languages

| Method | Endpoint                         | Description         |
| ------ | -------------------------------- | ------------------- |
| GET    | `/languages`                     | List languages      |
| POST   | `/languages`                     | Create language     |
| GET    | `/languages/{language_id}`       | Get language by id  |
| DELETE | `/languages/{language_id}`       | Delete language     |
| GET    | `/languages/{language_id}/films` | Films of a language |

---

## Countries

| Method | Endpoint                         | Description         |
| ------ | -------------------------------- | ------------------- |
| GET    | `/countries`                     | List countries      |
| POST   | `/countries`                     | Create country      |
| GET    | `/countries/{country_id}`        | Get country by id   |
| DELETE | `/countries/{country_id}`        | Delete country      |
| GET    | `/countries/{country_id}/cities` | Cities of a country |

---

## Cities

| Method | Endpoint                      | Description         |
| ------ | ----------------------------- | ------------------- |
| GET    | `/cities`                     | List cities         |
| POST   | `/cities`                     | Create city         |
| GET    | `/cities/{city_id}`           | Get city by id      |
| DELETE | `/cities/{city_id}`           | Delete city         |
| GET    | `/cities/{city_id}/addresses` | Addresses of a city |

---

## Addresses

| Method | Endpoint                  | Description            |
| ------ | ------------------------- | ---------------------- |
| GET    | `/addresses`              | List addresses         |
| POST   | `/addresses`              | Create address         |
| GET    | `/addresses/{address_id}` | Get address by id      |
| PUT    | `/addresses/{address_id}` | Full update address    |
| PATCH  | `/addresses/{address_id}` | Partial update address |
| DELETE | `/addresses/{address_id}` | Delete address         |

---

## Films

| Method | Endpoint                       | Description           |
| ------ | ------------------------------ | --------------------- |
| GET    | `/films`                       | List films            |
| POST   | `/films`                       | Create film           |
| GET    | `/films/{film_id}`             | Get film by id        |
| PUT    | `/films/{film_id}`             | Full update film      |
| PATCH  | `/films/{film_id}`             | Partial update film   |
| DELETE | `/films/{film_id}`             | Delete film           |
| GET    | `/films/{film_id}/inventories` | Inventories of a film |

---

## Film Actors

| Method | Endpoint                             | Description            |
| ------ | ------------------------------------ | ---------------------- |
| GET    | `/films/{film_id}/actors`            | Actors of a film       |
| POST   | `/films/{film_id}/actors`            | Add actor to film      |
| DELETE | `/films/{film_id}/actors/{actor_id}` | Remove actor from film |

---

## Film Categories

| Method | Endpoint                                    | Description               |
| ------ | ------------------------------------------- | ------------------------- |
| GET    | `/films/{film_id}/categories`               | Categories of a film      |
| POST   | `/films/{film_id}/categories`               | Add category to film      |
| DELETE | `/films/{film_id}/categories/{category_id}` | Remove category from film |

---

## Stores

| Method | Endpoint                         | Description            |
| ------ | -------------------------------- | ---------------------- |
| GET    | `/stores`                        | List stores            |
| POST   | `/stores`                        | Create store           |
| GET    | `/stores/{store_id}`             | Get store by id        |
| PUT    | `/stores/{store_id}`             | Full update store      |
| PATCH  | `/stores/{store_id}`             | Partial update store   |
| DELETE | `/stores/{store_id}`             | Delete store           |
| GET    | `/stores/{store_id}/staffs`      | Staff of a store       |
| GET    | `/stores/{store_id}/customers`   | Customers of a store   |
| GET    | `/stores/{store_id}/inventories` | Inventories of a store |

---

## Staffs

| Method | Endpoint                      | Description          |
| ------ | ----------------------------- | -------------------- |
| GET    | `/staffs`                     | List staff           |
| POST   | `/staffs`                     | Create staff         |
| GET    | `/staffs/{staff_id}`          | Get staff by id      |
| PUT    | `/staffs/{staff_id}`          | Full update staff    |
| PATCH  | `/staffs/{staff_id}`          | Partial update staff |
| DELETE | `/staffs/{staff_id}`          | Delete staff         |
| GET    | `/staffs/{staff_id}/rentals`  | Rentals of a staff   |
| GET    | `/staffs/{staff_id}/payments` | Payments of a staff  |

---

## Customers

| Method | Endpoint                            | Description             |
| ------ | ----------------------------------- | ----------------------- |
| GET    | `/customers`                        | List customers          |
| POST   | `/customers`                        | Create customer         |
| GET    | `/customers/{customer_id}`          | Get customer by id      |
| PUT    | `/customers/{customer_id}`          | Full update customer    |
| PATCH  | `/customers/{customer_id}`          | Partial update customer |
| DELETE | `/customers/{customer_id}`          | Delete customer         |
| GET    | `/customers/{customer_id}/rentals`  | Rentals of a customer   |
| GET    | `/customers/{customer_id}/payments` | Payments of a customer  |

---

## Inventories

| Method | Endpoint                              | Description             |
| ------ | ------------------------------------- | ----------------------- |
| GET    | `/inventories`                        | List inventories        |
| POST   | `/inventories`                        | Create inventory        |
| GET    | `/inventories/{inventory_id}`         | Get inventory by id     |
| DELETE | `/inventories/{inventory_id}`         | Delete inventory        |
| GET    | `/inventories/{inventory_id}/rentals` | Rentals of an inventory |

---

## Rentals

| Method | Endpoint                        | Description             |
| ------ | ------------------------------- | ----------------------- |
| GET    | `/rentals`                      | List rentals            |
| POST   | `/rentals`                      | Create rental           |
| GET    | `/rentals/{rental_id}`          | Get rental by id        |
| PUT    | `/rentals/{rental_id}`          | Full update rental      |
| PATCH  | `/rentals/{rental_id}`          | Partial update rental   |
| DELETE | `/rentals/{rental_id}`          | Delete rental           |
| POST   | `/rentals/{rental_id}/return`   | Mark rental as returned |
| GET    | `/rentals/{rental_id}/payments` | Payments of a rental    |

---

## Payments

| Method | Endpoint                 | Description            |
| ------ | ------------------------ | ---------------------- |
| GET    | `/payments`              | List payments          |
| POST   | `/payments`              | Create payment         |
| GET    | `/payments/{payment_id}` | Get payment by id      |
| PUT    | `/payments/{payment_id}` | Full update payment    |
| PATCH  | `/payments/{payment_id}` | Partial update payment |
| DELETE | `/payments/{payment_id}` | Delete payment         |

---

## Summary

| Resource        | CRUD  | Nested / Special                        |
| --------------- | ----- | --------------------------------------- |
| Actors          | Full  | `/films`                                |
| Categories      | C/R/D | `/films`                                |
| Languages       | C/R/D | `/films`                                |
| Countries       | C/R/D | `/cities`                               |
| Cities          | C/R/D | `/addresses`                            |
| Addresses       | Full  | —                                       |
| Films           | Full  | `/inventories`                          |
| Film Actors     | —     | GET/POST/DELETE                         |
| Film Categories | —     | GET/POST/DELETE                         |
| Stores          | Full  | `/staffs`, `/customers`, `/inventories` |
| Staffs          | Full  | `/rentals`, `/payments`                 |
| Customers       | Full  | `/rentals`, `/payments`                 |
| Inventories     | C/R/D | `/rentals`                              |
| Rentals         | Full  | `/return`, `/payments`                  |
| Payments        | Full  | —                                       |
