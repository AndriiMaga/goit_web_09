import scrapy


class QuotesSpider(scrapy.Spider):
    name = "quotes"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com"]
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.saved_authors = set()

    def parse(self, response):
        for quote in response.css('div.quote'):
            author_link = quote.css('span a::attr(href)').get()
            if author_link not in self.saved_authors:
                self.saved_authors.add(author_link)
                yield response.follow(author_link, callback=self.parse_author)
            yield {
                "quote": quote.css('span.text::text').get(),
                "author": quote.css('small.author::text').get(),
                "tags": quote.css('div.tags a.tag::text').getall()
            }

        next_link = response.css('li.next a::attr(href)').get()
        if next_link:
            yield response.follow(next_link, callback=self.parse)


    def parse_author(self, response):
        fullname = response.css('.author-title::text').get()
        born_date = response.css('.author-born-date::text').get()
        born_location = response.css('.author-born-location::text').get().strip()
        description = response.css('.author-description::text').get().strip()
        yield {
            "fullname": fullname,
            "born_date": born_date,
            "born_location": born_location,
            "description": description}



