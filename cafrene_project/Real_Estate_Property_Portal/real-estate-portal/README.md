# EstateHub — Real Estate Property Listing, Bidding, and Virtual Tour Portal

**Academic project | Java 21+ | Spring Boot 3.5 | Maven | MySQL | HTML/CSS/JavaScript**

EstateHub is a web-based academic demonstration portal where sellers submit property listings, buyers explore approved properties and place offers, and sellers respond to bids. A seller can attach a virtual-tour URL (video, 360 panorama or interactive 3D tour) and buyers can request a tour booking.

## 1. Features included

- Buyer and seller registration; login/logout using a server-side HTTP session.
- Admin account seeded automatically for local development.
- Seller property submission and editing.
- Admin listing moderation (approve/reject/activate).
- Public search by text, property type and price range (price range is supported by API).
- Buyers can place bids; sellers can accept or reject them.
- Virtual tour records with VIDEO, PANORAMIC_360 or INTERACTIVE_3D type and a URL.
- Buyer tour booking requests.
- Buyer favorites and notifications.
- Responsive HTML/CSS/JavaScript landing page.
- MySQL persistence through Spring Data JPA.

## 2. Technology

| Layer | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript Fetch API |
| Backend | Java, Spring Boot REST |
| Persistence | Spring Data JPA / Hibernate |
| Database | MySQL (XAMPP) |
| Build | Maven |
| Password hashing | BCrypt |

## 3. Requirements

- JDK 21 or newer (project compiles with Java release 21).
- MySQL server. XAMPP is suitable.
- Maven 3.9+ (NetBeans may provide a bundled Maven).
- Internet access for the first Maven dependency download.

## 4. Run on Windows

1. Extract the ZIP to a normal folder, for example `C:\JavaProjects\real-estate-portal`.
2. Start **MySQL** in XAMPP. Apache is not required because Spring Boot serves the website.
3. The app uses MySQL `localhost:3306`, username `root`, and an empty password by default.
4. If your MySQL username/password differs, set environment variables before running:
   - `DB_USERNAME`
   - `DB_PASSWORD`
   - optionally `DB_URL`
5. Double-click `run.bat`. Alternatively open this folder in NetBeans as an existing Maven project and run it.
6. Wait for Spring Boot to finish starting, then open **http://localhost:8080**.

The database `real_estate_portal` is created automatically if the MySQL user has permission. You can also run `database/create_database.sql` in phpMyAdmin first.

## 5. Development admin account

For local coursework demonstration only:

- Email: `admin@portal.local`
- Password: `Admin@12345`

Change this password and remove/replace the development seed account before any real deployment. Do not expose this demo application to the public internet.

## 6. First-use workflow

1. Login as admin using the development account.
2. Register a separate account with role **SELLER**.
3. Register another account with role **BUYER**.
4. Seller submits a property using the API (sample below).
5. Admin approves its listing.
6. Buyer can find the property, place a bid and add it to favorites.
7. Seller can view incoming bids and accept/reject them.
8. Seller adds a virtual tour URL and buyer requests a booking.

The landing page includes listing search and registration/login. The remaining coursework operations are exposed through documented REST endpoints; this ZIP is a backend + starter frontend, not a finished commercial marketplace UI.

## 7. API overview

All endpoints are under `/api`. Login creates a session cookie; keep browser credentials enabled when calling the API.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/auth/register` | Create buyer/seller |
| POST | `/auth/login` | Login |
| GET | `/auth/me` | Current session user |
| POST | `/auth/logout` | Logout |
| GET | `/listings` | Public listings |
| GET | `/properties/search?q=&type=&min=&max=` | Search properties |
| GET | `/properties/{id}` | Property details |
| POST | `/properties` | Seller submits property |
| PUT | `/properties/{id}` | Owner/admin updates property |
| GET | `/my/properties` | Seller's properties |
| POST | `/listings/{id}/bids` | Buyer places bid |
| GET | `/my/bids` | Buyer's bids |
| GET | `/seller/bids` | Seller's received bids |
| POST | `/bids/{id}/accept` | Seller accepts bid |
| POST | `/bids/{id}/reject` | Seller rejects bid |
| POST | `/properties/{id}/tours` | Seller adds a tour |
| GET | `/properties/{id}/tours` | View tours for a property |
| POST | `/tours/{id}/bookings` | Buyer requests a tour booking |
| GET | `/my/bookings` | Buyer's bookings |
| POST | `/properties/{id}/favorites` | Add favorite |
| DELETE | `/properties/{id}/favorites` | Remove favorite |
| GET | `/my/favorites` | List favorites |
| GET | `/my/notifications` | List notifications |
| GET | `/admin/users` | Admin lists users |
| GET | `/admin/listings` | Admin lists all listings |
| POST | `/admin/listings/{id}/status` | Admin moderates listing |

### Example: register a seller

```json
{
  "fullName": "Amina Seller",
  "email": "amina@example.com",
  "password": "ChangeMe123!",
  "phone": "+255700000000",
  "role": "SELLER"
}
```

### Example: create a property (after seller login)

```json
{
  "title": "Three Bedroom House",
  "description": "A family house with parking and a garden.",
  "location": "Mbezi Beach, Dar es Salaam",
  "price": 150000000,
  "bedrooms": 3,
  "bathrooms": 2,
  "propertyType": "HOUSE",
  "coverImageUrl": "https://example.com/house.jpg"
}
```

The newly created listing begins with `PENDING`; admin must approve it before it appears in public search.

### Example: admin approves listing

```json
{
  "status": "ACTIVE"
}
```

Send this to `POST /api/admin/listings/{listingId}/status` while logged in as admin.

### Example: place a bid

```json
{
  "amount": 142000000
}
```

Send to `POST /api/listings/{listingId}/bids` while logged in as a buyer.

## 8. Class diagram and documentation

- `docs/PROJECT_GUIDE.md` — explanation of the whole system, layers, every main class, and a learning path.
- `docs/CLASS_DIAGRAM.md` — Mermaid UML class diagram.
- `docs/assets/class-diagram.svg` — diagram image that can be opened in a browser or inserted into a report.
- `docs/DEMO_VIDEO_SCRIPT.md` — storyboard and narration for recording a short project demonstration.

## 9. Important academic / production limitations

This is a functional academic starter implementation, not a production-ready property marketplace. Before real deployment, add stronger authorization policies, CSRF protection appropriate to the chosen frontend, rate limiting, audit logs, secure secret management, email verification/password reset, robust upload validation and storage, pagination, automated tests, and HTTPS.

- Virtual tours are represented by URLs. The app does not itself generate 360-degree imagery or host video files.
- Property images are currently represented by an image URL. A secure upload pipeline and cloud/local media storage are future enhancements.
- Bidding is an offer-and-response workflow, not a timed auction engine. There is no payment gateway or legal property transfer workflow.
- The starter frontend is intentionally small; seller/admin dashboards can be expanded as part of the coursework.

## 10. Troubleshooting

- **Cannot connect to MySQL:** start MySQL in XAMPP and check port 3306.
- **Access denied for user:** set `DB_USERNAME` and `DB_PASSWORD` to your local MySQL credentials.
- **Port 8080 is in use:** stop the other application or set `server.port=8081` in `application.properties`.
- **`mvn` is not recognized:** open the project in NetBeans as an existing Maven project, or install Maven and add its `bin` folder to PATH.
- **Maven dependency download fails:** check internet connection and retry.

