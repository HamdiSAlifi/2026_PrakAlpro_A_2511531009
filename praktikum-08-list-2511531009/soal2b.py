notifications = ["chat", "promo", "promo", "email"]
for item in notifications:
    if item == "promo":
        notifications.remove(item)
print(notifications)
