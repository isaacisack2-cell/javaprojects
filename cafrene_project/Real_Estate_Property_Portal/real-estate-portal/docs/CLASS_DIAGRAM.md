# UML Class Diagram

The diagram below describes the main domain classes and their associations.

```mermaid
classDiagram
direction TB
class User {
  Long id
  String fullName
  String email
  String passwordHash
  String phone
  UserRole role
}
class Property {
  Long id
  String title
  String description
  String location
  double price
  int bedrooms
  int bathrooms
  PropertyType propertyType
  String coverImageUrl
}
class Listing {
  Long id
  ListingStatus status
  boolean biddingEnabled
}
class Bid {
  Long id
  double amount
  BidStatus status
  LocalDateTime createdAt
}
class VirtualTour {
  Long id
  String title
  String description
  TourType tourType
  String tourUrl
}
class TourBooking {
  Long id
  LocalDateTime preferredDateTime
  String status
}
class Favorite {
  Long id
}
class Notification {
  Long id
  String message
  boolean read
}
class UserRole {
  <<enumeration>>
  BUYER
  SELLER
  ADMIN
}
class PropertyType {
  <<enumeration>>
  HOUSE
  APARTMENT
  LAND
  COMMERCIAL
}
class ListingStatus {
  <<enumeration>>
  PENDING
  APPROVED
  REJECTED
  ACTIVE
  SOLD
  RENTED
  CLOSED
}
class BidStatus {
  <<enumeration>>
  PENDING
  ACCEPTED
  REJECTED
  WITHDRAWN
}
class TourType {
  <<enumeration>>
  VIDEO
  PANORAMIC_360
  INTERACTIVE_3D
}
User "1" --> "0..*" Property : seller owns
Property "1" --> "1" Listing : advertised as
Listing "1" --> "0..*" Bid : receives
User "1" --> "0..*" Bid : buyer places
Property "1" --> "0..*" VirtualTour : has
VirtualTour "1" --> "0..*" TourBooking : booked for
User "1" --> "0..*" TourBooking : requests
User "1" --> "0..*" Favorite : saves
Property "1" --> "0..*" Favorite : saved by
User "1" --> "0..*" Notification : receives
User --> UserRole
Property --> PropertyType
Listing --> ListingStatus
Bid --> BidStatus
VirtualTour --> TourType
```

## Relationship explanation

- One seller can own many properties; each property has one seller.
- Each property has one listing record in this implementation.
- One listing can receive many bids; each bid belongs to one buyer.
- One property can have multiple virtual tour records.
- A buyer can request multiple tour bookings.
- A buyer can favorite multiple properties; duplicate buyer/property favorites are prevented.
- A user can receive multiple notifications.
