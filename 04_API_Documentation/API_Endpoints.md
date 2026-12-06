# Linkora API Documentation

The following API routes are documented in the PBL report (Section 3.10, pages 13-14). They are an API design/contract, not confirmation that a deployed backend currently exposes them.

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/register` | Create a user account |
| POST | `/api/login` | Authenticate and start a session |
| POST | `/api/logout` | End the current session |
| GET, PUT | `/api/users/<id>` | View or update a user profile |
| POST | `/api/posts` | Create a post |
| GET | `/api/feed` | Retrieve the personalized news feed |
| DELETE | `/api/posts/<id>` | Delete the user's own post |
| POST | `/api/posts/<id>/like` | Like or unlike a post |
| POST | `/api/posts/<id>/comments` | Add a comment |
| POST | `/api/users/<id>/follow` | Follow or unfollow a user |
| GET | `/api/search?q=` | Search for users |
| POST, GET | `/api/messages` | Send or retrieve messages |
| GET | `/api/notifications` | Retrieve notifications |

## General notes

- Authentication is described as session-based.
- Passwords should be stored as salted hashes, never as plain text.
- Validate inputs on both client and server.
- Use parameterized queries or an ORM to reduce SQL injection risk.
- Escape user-generated content to reduce XSS risk.
- Apply role-based access controls to administrator/moderator functions.
- Use CSRF protection for state-changing requests and HTTPS in production.

## Not specified in the report

The report does not define exact JSON request/response schemas, status codes for every endpoint, token format, pagination query parameters, or a deployed base URL. Those details should be added after backend implementation and testing.
