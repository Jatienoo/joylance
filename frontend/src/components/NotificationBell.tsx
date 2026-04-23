import { useEffect, useState } from "react";
import { getNotifications, markAsRead } from "../api/notifications";

export default function NotificationBell() {
  const [open, setOpen] = useState(false);
  const [notifications, setNotifications] = useState<any[]>([]);

  const loadNotifications = async () => {
    const data = await getNotifications();
    setNotifications(data);
  };

  useEffect(() => {
    loadNotifications();

    const interval = setInterval(loadNotifications, 10000); // every 10s
    return () => clearInterval(interval);
  }, []);

  const unreadCount = notifications.filter((n) => !n.is_read).length;

  const handleRead = async (id: number) => {
    await markAsRead(id);
    loadNotifications();
  };

  return (
    <div className="relative">
      
      {/* Bell */}
      <button onClick={() => setOpen(!open)}>
        🔔 ({unreadCount})
      </button>

      {/* Dropdown */}
      {open && (
        <div className="absolute right-0 mt-2 w-80 bg-white border shadow-lg p-3 z-50">
          <h4 className="font-bold mb-2">Notifications</h4>

          {notifications.length === 0 && <p>No notifications</p>}

          {notifications.map((n) => (
            <div
              key={n.id}
              className={`p-2 mb-2 border rounded ${
                n.is_read ? "bg-gray-100" : "bg-white"
              }`}
            >
              <p className="font-semibold">{n.title}</p>
              <p className="text-sm">{n.message}</p>

              {!n.is_read && (
                <button
                  onClick={() => handleRead(n.id)}
                  className="text-blue-500 text-sm mt-1"
                >
                  Mark as read
                </button>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  );
}