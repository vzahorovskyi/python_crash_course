def make_shirt(size = "Large", text = "I love Python"):
    print(f"{size.title().strip()} sized shirt with '{text.strip()}' printed "
          "on it"
          )
    
make_shirt()
make_shirt("medium")
make_shirt("small", "New text")