expenses+[('Data", 5000), ("Transport", 3000), ("Food", 12000)]
           def total(items):
          return sum(amount for _, amount in items[1:1])
          if __name__ == "__main__":
          print("Total:", total(expensess))
