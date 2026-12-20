# USER GUIDE
## Restaurant Booking App

Welcome to the Restaurant Booking App! This guide will help you navigate the system as a customer.

---

## Table of Contents

1. [Getting Started](#getting-started)
2. [Creating an Account](#creating-an-account)
3. [Logging In](#logging-in)
4. [Browsing the Menu](#browsing-the-menu)
5. **Making a Booking**](#making-a-booking)
6. [Managing Your Bookings](#managing-your-bookings)
7. [Waiting List](#waiting-list)
8. [Logging Out](#logging-out)

---

## 1. Getting Started

Open your browser and go to: **http://127.0.0.1:8000/** (local development) or your deployed Heroku URL.

The navigation bar at the top contains links to:
- **Home** – Welcome page with featured dishes
- **Menus** – Browse all menu items
- **About Us** – Restaurant history, team, and gallery
- **Book Now** – Create a new booking
- **Login / Sign Up** – Authentication
- **Profile** – Your bookings (when logged in)
- **Logout** – Sign out (when logged in)

---

## 2. Creating an Account

1. Click **Sign Up** in the navigation bar.
2. Fill in the registration form:
   - Username
   - Email address
   - Password (confirm password)
3. Click **Sign Up**.
4. You will be automatically logged in and redirected to your profile page.

---

## 3. Logging In

1. Click **Login** in the navigation bar.
2. Enter your username or email and password.
3. Click **Sign In**.
4. You will be redirected to your profile page.

---

## 4. Browsing the Menu

1. Click **Menus** in the navigation bar.
2. You will see all menu items with images, titles, and descriptions.
3. Click **View Menu** on any item to see full details.
4. Click **← Back to Menu** to return to the menu list.

---

## 5. Making a Booking

1. Click **Book Now** in the navigation bar (or **Book Now** button on the home page).
2. Fill in the booking form:
   - **Booking Date:** Select a date (must be in the future, max 180 days ahead)
   - **Booking Time:** Select a time (12:00 – 22:00, in 30-minute intervals)
   - **Number of Guests:** Enter party size (minimum 1)
   - **Special Requests:** Optional (e.g., "Window seat", "Allergy info")
3. Click **Save Booking**.
4. If a table is available, your booking is created with status **Pending**.
5. If no table is available, you will see an error message and can choose to join the waiting list instead.

---

## 6. Managing Your Bookings

1. Click **Profile** in the navigation bar (when logged in).
2. You will see a table of all your bookings with:
   - Date and Time
   - Table Number
   - Number of Guests
   - Status (Pending, Confirmed, Rejected, Cancelled)
   - Actions (Edit / Cancel)
3. **Edit:** Click Edit to modify date, time, guests, or special requests.
4. **Cancel:** Click Cancel to cancel a booking. You will be asked to confirm.

> **Note:** You cannot edit a cancelled booking.

---

## 7. Waiting List

If no table is available for your preferred date/time:

### Joining the Waiting List

1. When you try to book and no table is available, you will see an option to join the waiting list.
2. Alternatively, go to the booking form and submit when tables are full – the system will offer the waiting list option.
3. Your entry is created with status **Waiting**.
4. You can view all your waiting list entries by clicking **Profile** → Waiting List section (or directly from the waiting list page).

### Accepting an Offered Seat

When a table becomes available (someone cancels), the system offers the seat to the first eligible person on the waiting list:

1. Your entry status changes to **Offered**.
2. Go to your waiting list page.
3. Click **Accept Offer** to claim the seat.
4. A new booking is created with status **Pending**.
5. If you decline, click **Decline** to cancel your waiting list entry.

### Leaving the Waiting List

1. Go to your waiting list page.
2. Click **Leave** next to any entry with status **Waiting** or **Offered**.
3. Confirm your action.
4. The entry status changes to **Cancelled**.

---

## 8. Logging Out

1. Click **Logout** in the navigation bar.
2. You will be redirected to the home page.

---

## Frequently Asked Questions

**Q: Can I book more than 180 days in advance?**
A: No. The maximum booking window is 180 days.

**Q: What is the minimum party size?**
A: 1 guest.

**Q: What are the restaurant's operating hours?**
A: 12:00 PM to 10:00 PM, with bookings available in 30-minute intervals.

**Q: Can I edit a cancelled booking?**
A: No. Cancelled bookings cannot be edited. Create a new booking instead.

**Q: How do I know if my waiting list offer is still valid?**
A: Check your waiting list page. Offers remain valid until you accept or decline them.

**Q: Can someone else accept my offered seat?**
A: No. Only the owner of the waiting list entry can accept or decline the offer.

---

## Support

For issues or questions, contact the restaurant administrator or check the system documentation.
