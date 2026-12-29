class Issue:

    def __init__(self, id, title, priority, status):
        self.id = id
        self.title = title
        self.priority = priority
        self.status = status

    def __str__(self):
        return (
            f"ID: {self.id} | "
            f"Title: {self.title} | "
            f"Priority: {self.priority} | "
            f"Status: {self.status}"
        )