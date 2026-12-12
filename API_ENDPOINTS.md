# DVD Rental API – Full Endpoint List

Auth header for protected routes:

```http
Authorization: Bearer <access_token>
```

| Access          | Meaning                    |
| --------------- | -------------------------- |
| **Public**      | No token required          |
| **Admin**       | Any active admin           |
| **Super Admin** | `is_super_admin=true` only |

---

## System

| Method | Endpoint  | Access | Description         |
| ------ | --------- | ------ | ------------------- |
| GET    | `/`       | Public | Welcome message     |
| GET    | `/health` | Public | Server health check |

---

## Admins

| Method | Endpoint                  | Access      | Description           |
| ------ | ------------------------- | ----------- | --------------------- |
| POST   | `/admins/login`           | Public      | Login and get tokens  |
| POST   | `/admins/refresh`         | Public      | Refresh access token  |
| GET    | `/admins/me`              | Admin       | Current admin profile |
| POST   | `/admins/change-password` | Admin       | Change own password   |
| GET    | `/admins`                 | Super Admin | List admins           |
| POST   | `/admins`                 | Super Admin | Create admin          |
| GET    | `/admins/{admin_id}`      | Super Admin | Get admin by id       |
| PATCH  | `/admins/{admin_id}`      | Super Admin | Partial update admin  |
| DELETE | `/admins/{admin_id}`      | Super Admin | Delete admin          |

---

## Actors

| Method | Endpoint                   | Access | Description                       |
| ------ | -------------------------- | ------ | --------------------------------- |
| GET    | `/actors`                  | Public | List actors (paginated + filters) |
| GET    | `/actors/{actor_id}`       | Public | Get actor by id                   |
| GET    | `/actors/{actor_id}/films` | Public | Films of an actor                 |
| POST   | `/actors`                  | Admin  | Create actor                      |
| PUT    | `/actors/{actor_id}`       | Admin  | Full update actor                 |
| PATCH  | `/actors/{actor_id}`       | Admin  | Partial update actor              |
| DELETE | `/actors/{actor_id}`       | Admin  | Delete actor                      |

---

## Categories

| Method | Endpoint                          | Access | Description         |
| ------ | --------------------------------- | ------ | ------------------- |
| GET    | `/categories`                     | Public | List categories     |
| GET    | `/categories/{category_id}`       | Public | Get category by id  |
| GET    | `/categories/{category_id}/films` | Public | Films of a category |
| POST   | `/categories`                     | Admin  | Create category     |
| DELETE | `/categories/{category_id}`       | Admin  | Delete category     |

---

## Languages

| Method | Endpoint                         | Access | Description         |
| ------ | -------------------------------- | ------ | ------------------- |
| GET    | `/languages`                     | Public | List languages      |
| GET    | `/languages/{language_id}`       | Public | Get language by id  |
| GET    | `/languages/{language_id}/films` | Public | Films of a language |
| POST   | `/languages`                     | Admin  | Create language     |
| DELETE | `/languages/{language_id}`       | Admin  | Delete language     |

---

## Countries

| Method | Endpoint                         | Access | Description         |
| ------ | -------------------------------- | ------ | ------------------- |
| GET    | `/countries`                     | Public | List countries      |
| GET    | `/countries/{country_id}`        | Public | Get country by id   |
| GET    | `/countries/{country_id}/cities` | Public | Cities of a country |
| POST   | `/countries`                     | Admin  | Create country      |
| DELETE | `/countries/{country_id}`        | Admin  | Delete country      |

---

## Cities

| Method | Endpoint                      | Access | Description         |
| ------ | ----------------------------- | ------ | ------------------- |
| GET    | `/cities`                     | Public | List cities         |
| GET    | `/cities/{city_id}`           | Public | Get city by id      |
| POST   | `/cities`                     | Admin  | Create city         |
| DELETE | `/cities/{city_id}`           | Admin  | Delete city         |
| GET    | `/cities/{city_id}/addresses` | Admin  | Addresses of a city |

---

## Addresses

| Method | Endpoint                  | Access | Description            |
| ------ | ------------------------- | ------ | ---------------------- |
| GET    | `/addresses`              | Admin  | List addresses         |
| POST   | `/addresses`              | Admin  | Create address         |
| GET    | `/addresses/{address_id}` | Admin  | Get address by id      |
| PUT    | `/addresses/{address_id}` | Admin  | Full update address    |
| PATCH  | `/addresses/{address_id}` | Admin  | Partial update address |
| DELETE | `/addresses/{address_id}` | Admin  | Delete address         |

---

## Films

| Method | Endpoint                       | Access | Description           |
| ------ | ------------------------------ | ------ | --------------------- |
| GET    | `/films`                       | Public | List films            |
| GET    | `/films/{film_id}`             | Public | Get film by id        |
| POST   | `/films`                       | Admin  | Create film           |
| PUT    | `/films/{film_id}`             | Admin  | Full update film      |
| PATCH  | `/films/{film_id}`             | Admin  | Partial update film   |
| DELETE | `/films/{film_id}`             | Admin  | Delete film           |
| GET    | `/films/{film_id}/inventories` | Admin  | Inventories of a film |

---

## Film Actors

| Method | Endpoint                             | Access | Description            |
| ------ | ------------------------------------ | ------ | ---------------------- |
| GET    | `/films/{film_id}/actors`            | Public | Actors of a film       |
| POST   | `/films/{film_id}/actors`            | Admin  | Add actor to film      |
| DELETE | `/films/{film_id}/actors/{actor_id}` | Admin  | Remove actor from film |

---

## Film Categories

| Method | Endpoint                                    | Access | Description               |
| ------ | ------------------------------------------- | ------ | ------------------------- |
| GET    | `/films/{film_id}/categories`               | Public | Categories of a film      |
| POST   | `/films/{film_id}/categories`               | Admin  | Add category to film      |
| DELETE | `/films/{film_id}/categories/{category_id}` | Admin  | Remove category from film |

---

## Stores

| Method | Endpoint                         | Access | Description            |
| ------ | -------------------------------- | ------ | ---------------------- |
| GET    | `/stores`                        | Admin  | List stores            |
| POST   | `/stores`                        | Admin  | Create store           |
| GET    | `/stores/{store_id}`             | Admin  | Get store by id        |
| PUT    | `/stores/{store_id}`             | Admin  | Full update store      |
| PATCH  | `/stores/{store_id}`             | Admin  | Partial update store   |
| DELETE | `/stores/{store_id}`             | Admin  | Delete store           |
| GET    | `/stores/{store_id}/staffs`      | Admin  | Staff of a store       |
| GET    | `/stores/{store_id}/customers`   | Admin  | Customers of a store   |
| GET    | `/stores/{store_id}/inventories` | Admin  | Inventories of a store |

---

## Staffs

| Method | Endpoint                      | Access | Description          |
| ------ | ----------------------------- | ------ | -------------------- |
| GET    | `/staffs`                     | Admin  | List staff           |
| POST   | `/staffs`                     | Admin  | Create staff         |
| GET    | `/staffs/{staff_id}`          | Admin  | Get staff by id      |
| PUT    | `/staffs/{staff_id}`          | Admin  | Full update staff    |
| PATCH  | `/staffs/{staff_id}`          | Admin  | Partial update staff |
| DELETE | `/staffs/{staff_id}`          | Admin  | Delete staff         |
| GET    | `/staffs/{staff_id}/rentals`  | Admin  | Rentals of a staff   |
| GET    | `/staffs/{staff_id}/payments` | Admin  | Payments of a staff  |

---

## Customers

| Method | Endpoint                            | Access | Description             |
| ------ | ----------------------------------- | ------ | ----------------------- |
| GET    | `/customers`                        | Admin  | List customers          |
| POST   | `/customers`                        | Admin  | Create customer         |
| GET    | `/customers/{customer_id}`          | Admin  | Get customer by id      |
| PUT    | `/customers/{customer_id}`          | Admin  | Full update customer    |
| PATCH  | `/customers/{customer_id}`          | Admin  | Partial update customer |
| DELETE | `/customers/{customer_id}`          | Admin  | Delete customer         |
| GET    | `/customers/{customer_id}/rentals`  | Admin  | Rentals of a customer   |
| GET    | `/customers/{customer_id}/payments` | Admin  | Payments of a customer  |

---

## Inventories

| Method | Endpoint                              | Access | Description             |
| ------ | ------------------------------------- | ------ | ----------------------- |
| GET    | `/inventories`                        | Admin  | List inventories        |
| POST   | `/inventories`                        | Admin  | Create inventory        |
| GET    | `/inventories/{inventory_id}`         | Admin  | Get inventory by id     |
| DELETE | `/inventories/{inventory_id}`         | Admin  | Delete inventory        |
| GET    | `/inventories/{inventory_id}/rentals` | Admin  | Rentals of an inventory |

---

## Rentals

| Method | Endpoint                        | Access | Description             |
| ------ | ------------------------------- | ------ | ----------------------- |
| GET    | `/rentals`                      | Admin  | List rentals            |
| POST   | `/rentals`                      | Admin  | Create rental           |
| GET    | `/rentals/{rental_id}`          | Admin  | Get rental by id        |
| PUT    | `/rentals/{rental_id}`          | Admin  | Full update rental      |
| PATCH  | `/rentals/{rental_id}`          | Admin  | Partial update rental   |
| DELETE | `/rentals/{rental_id}`          | Admin  | Delete rental           |
| POST   | `/rentals/{rental_id}/return`   | Admin  | Mark rental as returned |
| GET    | `/rentals/{rental_id}/payments` | Admin  | Payments of a rental    |

---

## Payments

| Method | Endpoint                 | Access | Description            |
| ------ | ------------------------ | ------ | ---------------------- |
| GET    | `/payments`              | Admin  | List payments          |
| POST   | `/payments`              | Admin  | Create payment         |
| GET    | `/payments/{payment_id}` | Admin  | Get payment by id      |
| PUT    | `/payments/{payment_id}` | Admin  | Full update payment    |
| PATCH  | `/payments/{payment_id}` | Admin  | Partial update payment |
| DELETE | `/payments/{payment_id}` | Admin  | Delete payment         |

---

## Summary

| Resource        | CRUD    | Nested / Special                                | Access pattern                          |
| --------------- | ------- | ----------------------------------------------- | --------------------------------------- |
| Admins          | Partial | `/login`, `/refresh`, `/me`, `/change-password` | Public auth + Super Admin CRUD          |
| Actors          | Full    | `/films`                                        | Public read / Admin write               |
| Categories      | C/R/D   | `/films`                                        | Public read / Admin write               |
| Languages       | C/R/D   | `/films`                                        | Public read / Admin write               |
| Countries       | C/R/D   | `/cities`                                       | Public read / Admin write               |
| Cities          | C/R/D   | `/addresses`                                    | Public read / Admin write (+ addresses) |
| Addresses       | Full    | —                                               | Admin only                              |
| Films           | Full    | `/inventories`                                  | Public read / Admin write               |
| Film Actors     | —       | GET/POST/DELETE                                 | Public read / Admin write               |
| Film Categories | —       | GET/POST/DELETE                                 | Public read / Admin write               |
| Stores          | Full    | `/staffs`, `/customers`, `/inventories`         | Admin only                              |
| Staffs          | Full    | `/rentals`, `/payments`                         | Admin only                              |
| Customers       | Full    | `/rentals`, `/payments`                         | Admin only                              |
| Inventories     | C/R/D   | `/rentals`                                      | Admin only                              |
| Rentals         | Full    | `/return`, `/payments`                          | Admin only                              |
| Payments        | Full    | —                                               | Admin only                              |
