class PaginationMeta:
    def __init__(self, page, page_size, total_items, total_pages):
        self.page = page
        self.page_size = page_size
        self.total_items = total_items
        self.total_pages = total_pages

class PaginatedExpenses:
    def __init__(self, data, pagination):
        self.data = data
        self.pagination = pagination