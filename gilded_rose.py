class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return f"{self.name}, {self.sell_in}, {self.quality}"

class GildedRose:
    def __init__(self, items):
        self.items = items

    def update_quality(self):
        for item in self.items:
            self._update_item_quality(item)
            self._update_sell_in(item)
            self._handle_expired_item(item)

    def _update_item_quality(self, item):
        if item.name == "Aged Brie":
            self._increase_quality(item)
        elif item.name == "Backstage passes to a TAFKAL80ETC concert":
            self._update_backstage_pass_quality(item)
        elif item.name != "Sulfuras, Hand of Ragnaros":
            self._decrease_quality(item)

    def _update_sell_in(self, item):
        if item.name != "Sulfuras, Hand of Ragnaros":
            item.sell_in -= 1

    def _handle_expired_item(self, item):
        if item.sell_in < 0:
            if item.name == "Aged Brie":
                self._increase_quality(item)
            elif item.name == "Backstage passes to a TAFKAL80ETC concert":
                item.quality = 0
            elif item.name != "Sulfuras, Hand of Ragnaros":
                self._decrease_quality(item)

    def _increase_quality(self, item):
        if item.quality < 50:
            item.quality += 1

    def _decrease_quality(self, item):
        if item.quality > 0:
            item.quality -= 1

    def _update_backstage_pass_quality(self, item):
        self._increase_quality(item)
        if item.sell_in < 11:
            self._increase_quality(item)
        if item.sell_in < 6:
            self._increase_quality(item)