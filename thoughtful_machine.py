def sort(width, height, length, mass):
    bulkly = 'bulkly'
    heavy = 'heavy'
    standard = 'STANDARD'
    special = 'SPECIAL'
    rejected = 'REJECTED'
    
    package_vol = bulkly if (width * height * length) >= 1000000 else 'Undefined'
    package_mass = heavy if (mass) >= 20 else 'Undefined'

    if package_vol==package_mass:
        return standard
    elif package_vol==bulkly and package_mass==heavy:
        return rejected
    elif package_vol==bulkly or package_mass==heavy: 
        return special
    else:
        'out of bounds'

print(sort(10,10,10,10))    
