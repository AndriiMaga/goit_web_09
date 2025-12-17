# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter
import json

class QuotesHwPipeline:
    def open_spider(self, spider):
        self.quotes = []
        self.authors = []

    def close_spider(self, spider):
        with open('qoutes.json', 'w', encoding='utf-8') as f:
            json.dump(self.quotes, f, ensure_ascii=False, indent=2)
        with open('authors.json', 'w', encoding='utf-8') as f:
            json.dump(self.authors, f, ensure_ascii=False, indent=2)

    def process_item(self, item, spider):
        if "quote" in item:
            self.quotes.append(item)
        if 'fullname' in item:
            self.authors.append(item)
        return item
