# Project Guide — EstateHub

## 1. Project purpose

The Real Estate Property Listing, Bidding, and Virtual Tour Portal is a web application that connects property sellers with potential buyers. Sellers publish property information. Buyers search listings, preview tours and submit price offers. Sellers make decisions about offers. Administrators review listings and manage platform users.

The project is divided into three technical layers:

1. **Presentation layer:** HTML, CSS and JavaScript in `src/main/resources/static`.
2. **Application layer:** REST controllers and `PortalService` in Java.
3. **Data layer:** JPA entities and Spring Data repositories, stored in MySQL.

## 2. Main user roles

- **BUYER:** searches public properties, bids, books tours, saves favorites and reads notifications.
- **SELLER:** creates/updates their own properties, adds tour links and decides on bids received for their properties.
- **ADMIN:** reviews listings and can inspect users and listings.

A role is not just a label on the screen. The backend must check the role and ownership before allowing protected operations.

## 3. Explanation of every main model class

### User
Represents a registered person. `id` is the primary key; `fullName`, `email`, `phone` hold profile data; `passwordHash` stores a BCrypt hash rather than the original password; `role` determines whether the person is a buyer, seller or admin; `createdAt` records registration time.

### Property
Represents the physical asset being marketed. It stores title, description, location, asking price, bedroom/bathroom counts, property type, cover image URL and its seller. The `seller` field is a `@ManyToOne` relationship because one seller may own multiple properties.

### Listing
Represents the advertisement/publication state of a property. It has a one-to-one relationship to Property, a moderation status and a bidding-enabled flag. Separating Listing from Property allows the property data and its publication lifecycle to be treated separately.

### Bid
Represents one buyer's offer for one listing. It stores the offered amount, buyer, listing, status and creation time. Many Bid records may belong to one Listing. A seller can accept or reject a pending bid.

### VirtualTour
Represents a digital tour entry associated with a property. `tourType` describes whether its URL points to a video, panoramic 360 experience or interactive 3D tour. This project stores a URL; it does not create 360 media itself.

### TourBooking
Represents a buyer's request to view a VirtualTour at a preferred date and time. Its status starts as `PENDING`.

### Favorite
Connects a buyer to a property the buyer wants to revisit. A unique database constraint prevents the same buyer from saving the same property twice.

### Notification
Stores a message for a particular user, together with a read flag and timestamp. The current implementation creates notifications for important listing and bidding events.

## 4. Enum classes

Enums restrict a field to known values:
- `UserRole`: BUYER, SELLER, ADMIN.
- `PropertyType`: HOUSE, APARTMENT, LAND, COMMERCIAL.
- `ListingStatus`: PENDING, APPROVED, REJECTED, ACTIVE, SOLD, RENTED, CLOSED.
- `BidStatus`: PENDING, ACCEPTED, REJECTED, WITHDRAWN.
- `TourType`: VIDEO, PANORAMIC_360, INTERACTIVE_3D.

## 5. Controller, service and repository classes

### RealEstatePortalApplication
The Spring Boot entry point. The `main` method starts the embedded web server and Spring application context.

### AuthController
Handles registration, login, logout and current-session lookup. It uses `PasswordEncoder` to hash and verify passwords. The user ID is stored in the HTTP session after successful login.

### PortalController
Defines the REST API routes for properties, listings, bids, tours, bookings, favorites and admin operations. A controller receives HTTP requests, reads request data and delegates business work to the service.

### PortalService
Contains application/business rules: seller ownership checks, buyer-only bidding, admin-only moderation, bid decisions and notification creation. Keeping these rules in a service makes them reusable and easier to test.

### ApiExceptionHandler
Converts common application and validation errors into JSON responses instead of returning a raw Java stack trace to the browser.

### AppConfig
Creates a BCrypt `PasswordEncoder` bean. A Spring bean is an object managed by the Spring container and injected where needed.

### DataInitializer
Creates a development-only administrator account when the database does not already contain it. Do not use the sample password in a public deployment.

### Repository interfaces
Spring Data JPA generates common database operations from these interfaces:
- `UserRepository`
- `PropertyRepository`
- `ListingRepository`
- `BidRepository`
- `VirtualTourRepository`
- `TourBookingRepository`
- `FavoriteRepository`
- `NotificationRepository`

`JpaRepository<Entity, Long>` provides methods such as `save`, `findById`, `findAll` and `delete`. Method names such as `findByBuyerId` are interpreted by Spring Data to generate queries.

## 6. Important annotations

- `@Entity`: tells JPA that a class maps to a database table.
- `@Table`: customizes the table name and constraints.
- `@Id`: marks the primary key.
- `@GeneratedValue`: lets the database generate an ID.
- `@Column`: configures a database column.
- `@ManyToOne`: many records can reference one related record.
- `@OneToOne`: one record is paired with one other record.
- `@JoinColumn`: names the foreign-key column.
- `@Enumerated(EnumType.STRING)`: stores enum names as readable text.
- `@RestController`: class returns HTTP response data, commonly JSON.
- `@RequestMapping`: sets a common URL prefix.
- `@GetMapping`, `@PostMapping`, `@PutMapping`, `@DeleteMapping`: map HTTP methods to Java methods.
- `@RequestBody`: converts incoming JSON into a Java object.
- `@PathVariable`: reads a value from a URL path.
- `@RequestParam`: reads a query-string value.
- `@Service`: marks business-logic component.
- `@Transactional`: runs a method inside a database transaction.
- `@Bean`: registers an object in the Spring application context.
- `@Valid`: triggers validation rules on request data.

## 7. What happens when a buyer places a bid?

1. Browser sends `POST /api/listings/{id}/bids` with a JSON amount.
2. `PortalController.placeBid` receives the request.
3. The controller reads the logged-in user from the HTTP session.
4. `PortalService.placeBid` checks that the user is a buyer, the listing is active, the bid is positive and the buyer is not bidding on their own property.
5. `BidRepository` saves the Bid record.
6. `NotificationRepository` stores a notification for the seller.
7. Spring returns the saved bid as JSON.

## 8. Learning / presentation order

1. Open the model package and understand the entities.
2. Study enum types and relationships.
3. Study repository interfaces and `JpaRepository`.
4. Study `PortalService` business rules.
5. Study `AuthController` and `PortalController`.
6. Read `application.properties` to understand MySQL connection.
7. Open `static/index.html`, `styles.css` and `app.js`.
8. Run the project and test the API using the browser or Postman.

## 9. Suggested improvements

For a stronger final-year or advanced coursework submission, implement automated tests, pagination, robust role-based authorization, image/video upload with validation, password reset, email notifications, audit history, timed auction rules if required, and an actual interactive 360 viewer.
