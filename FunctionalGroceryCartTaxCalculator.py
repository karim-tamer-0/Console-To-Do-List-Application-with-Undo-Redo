from functools import reduce

applyLeft = lambda f, g: lambda *args, **kwargs: g(f(*args, **kwargs))
pipe = lambda *functions: reduce(applyLeft, functions)
mapBy = lambda fun: lambda itr: map(fun, itr)



cart = [
    {'name': 'apple', 'category': 'fruit', 'price': 40, 'quantity': 3},
    {'name': 'banana', 'category': 'fruit', 'price': 40, 'quantity': 4},
    {'name': 'potato', 'category': 'vegetable', 'price': 20, 'quantity': 3},
    {'name': 'rosemary', 'category': 'herp', 'price': 5, 'quantity': 4},
    {'name': 'tomato', 'category': 'vegetable', 'price': 10, 'quantity': 5},
]

getItemTotal= lambda item: item['price'] * item['quantity']
getSubtotal=pipe(mapBy(getItemTotal), sum)

formatItem = lambda item: f'[{item['category']}] {item["name"]}({item["price"]}$) x {item["quantity"]} = {getItemTotal(item)}$'
joinWithNewline = lambda lines: '\n'.join(lines)

formatCart = pipe(mapBy(formatItem), joinWithNewline)

applyFixedTax = lambda amount: lambda item: {**item,'price_with_tax': item.get('price_with_tax', getItemTotal(item)) + amount}

applyItemTax = lambda percent: lambda item: {**item, 'price': item['price'] * (1 + percent / 100)}

applyGeneralTaxRate = lambda percent: lambda item: {**item,'price_with_tax': getItemTotal(item) * (1 + percent / 100)}

applyIf = lambda checker: lambda tax_func: lambda item: (tax_func(item) if checker(item) else item)

LUXURY_THRESHOLD = 100
isLuxury = lambda item: getItemTotal(item) > LUXURY_THRESHOLD
luxuryFixedTax = applyIf(isLuxury)(lambda item: {**item,'price_with_tax': item.get('price_with_tax', getItemTotal(item)) + 100})

singleItemTax = pipe(applyGeneralTaxRate(10),applyFixedTax(0),luxuryFixedTax)

processCart = lambda cart: list(mapBy(singleItemTax)(cart))
getTaxedTotal = pipe(mapBy(lambda item: item['price_with_tax']), sum)
taxedCart = processCart(cart)
newTotal = getTaxedTotal(taxedCart)

print("Original cart")
print(formatCart(cart))
print(f'Subtotal: {getSubtotal(cart)}')
print("*****************")

print("Taxed Cart:")
print(formatCart(taxedCart))
print(f"Total: {newTotal:.2f}$")

# print(format_cart(discounted_cart))
# print(f'Total: {new_total}')