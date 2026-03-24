from urllib.parse import urlencode

def build_pagination_links(base_url, page, page_size, total_pages, filters):
    def make_url(p):
        query = {**filters, "page": p, "page_size": page_size}
        return f"{base_url}?{urlencode(query)}"

    return {
        "self": make_url(page),
        "first": make_url(1),
        "prev": make_url(page - 1) if page > 1 else None,
        "next": make_url(page + 1) if page < total_pages else None,
        "last": make_url(total_pages)
    }