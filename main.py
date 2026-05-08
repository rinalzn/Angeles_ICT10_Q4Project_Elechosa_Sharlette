from pyscript import document

gallery = document.getElementById("gallery")
#the dictionary for the photos (with name, description, and image)
photos = [
    {
        "name": "Food mart",
        "desc": "Preperation for entrep!",
        "img": "food mart.png"
    },
    {
        "name": "Joint-Camp Out",
        "desc": "JCO of Grade 10 and Grade 6",
        "img": "jco.jpg"
    },
    {
        "name": "Intramurals",
        "desc": "Blue Bears, Yellow TIgers, Green Hornets, Red Bulldogs",
        "img": "intrams.jpg"
    },
    {
        "name": "Peace Congress",
        "desc": "Presentation of peace project",
        "img": "peace.jpg"
    }
]
#to create a card for the photos
for photo in photos:
    card = f"""
    <div class="col-md-3">
        <div class="card">
            <img src="{photo['img']}" class="card-img-top">
            <div class="card-body">
                <h5 class="card-title">{photo['name']}</h5>
                <p class="card-text">{photo['desc']}</p>
            </div>
        </div>
    </div>
    """

    gallery.innerHTML += card
