from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow CORS so your extension can access this locally

# List of domains considered "safe" for demo
SAFE_DOMAINS = ["google.com", "openai.com", "github.com", "microsoft.com","google.com", "youtube.com", "facebook.com", "twitter.com", "instagram.com", "linkedin.com", "wikipedia.org", "amazon.com", "reddit.com", "whatsapp.com",  
"microsoft.com", "netflix.com", "apple.com", "zoom.us", "discord.com", "tiktok.com", "pinterest.com", "twitch.tv", "spotify.com", "yahoo.com",  
"google.co.uk", "google.de", "google.fr", "google.jp", "google.com.br", "google.ru", "google.it", "google.es", "google.com.mx", "google.ca",  
"google.com.au", "google.co.in", "google.cn", "google.co.id", "google.com.tr", "blogspot.com", "wordpress.com", "medium.com", "shopify.com", "squarespace.com",  
"wixsite.com", "weebly.com", "tumblr.com", "github.io", "bit.ly", "mail.google.com", "drive.google.com", "docs.google.com", "maps.google.com", "play.google.com",  
"news.google.com", "cloudflare.com", "cdn.amazonaws.com", "s3.amazonaws.com", "api.twitter.com", "ebay.com", "alibaba.com", "aliexpress.com", "walmart.com", "target.com",  
"bestbuy.com", "etsy.com", "craigslist.org", "booking.com", "expedia.com", "github.com", "gitlab.com", "docker.com", "kubernetes.io", "digitalocean.com",  
"heroku.com", "aws.amazon.com", "azure.microsoft.com", "cloud.google.com", "oracle.com", "bbc.com", "cnn.com", "nytimes.com", "theguardian.com", "reuters.com",  
"bloomberg.com", "washingtonpost.com", "foxnews.com", "huffpost.com", "vice.com", "paypal.com", "stripe.com", "chase.com", "bankofamerica.com", "wellsfargo.com",  
"citi.com", "capitalone.com", "coinbase.com", "binance.com", "robinhood.com", "whitehouse.gov", "usa.gov", "nasa.gov", "harvard.edu", "mit.edu",  
"stanford.edu", "cambridge.org", "un.org","hotstar.com", "who.int", "cdc.gov", "dropbox.com", "slack.com", "trello.com", "notion.so", "quora.com",  
"stackoverflow.com", "imdb.com", "rottentomatoes.com", "soundcloud.com", "vimeo.com", "adobe.com", "canva.com", "figma.com", "autodesk.com", "zoho.com",  
"salesforce.com", "hubspot.com", "mailchimp.com", "constantcontact.com", "zendesk.com", "udemy.com", "coursera.org", "khanacademy.org", "edx.org", "skillshare.com",  
"duolingo.com", "codecademy.com", "udacity.com", "pluralsight.com", "lynda.com", "espn.com", "nba.com", "nfl.com", "mlb.com", "fifa.com",  
"uefa.com", "nhl.com", "cbssports.com", "bleacherreport.com", "si.com", "weather.com", "accuweather.com", "wunderground.com", "weather.gov", "noaa.gov",  
"bbc.co.uk", "sky.com", "itv.com", "channel4.com", "dailymail.co.uk", "telegraph.co.uk", "independent.co.uk", "metro.co.uk", "mirror.co.uk", "thesun.co.uk",  
"forbes.com", "businessinsider.com", "techcrunch.com", "wired.com", "theverge.com", "gizmodo.com", "engadget.com", "arstechnica.com", "cnet.com", "pcmag.com",  
"mashable.com", "buzzfeed.com", "vox.com", "polygon.com", "kotaku.com", "ign.com", "gamespot.com", "pcgamer.com", "rockpapershotgun.com", "eurogamer.net",  
"twitch.tv", "mixer.com", "dlive.tv", "smashcast.tv", "facebookgaming.com", "steampowered.com", "origin.com", "uplay.com", "epicgames.com", "gog.com",  
"itch.io", "humblebundle.com", "greenmangaming.com", "fanatical.com", "gamersgate.com", "nexusmods.com", "moddb.com", "indiedb.com", "gamejolt.com", "kongregate.com",  
"newgrounds.com", "armorgames.com", "miniclip.com", "addictinggames.com", "coolmathgames.com", "pogo.com", "bigfishgames.com", "popcap.com", "zynga.com", "king.com",  
"ea.com", "activision.com", "ubisoft.com", "take2games.com", "bandainamcoent.com", "sega.com", "capcom.com", "konami.com", "square-enix.com", "warnerbros.com",  
"disney.com", "universalpictures.com", "sonypictures.com", "paramount.com", "20thcenturystudios.com", "lionsgate.com", "mgm.com", "dreamworks.com", "pixar.com", "illumination.com",  
"nick.com", "cartoonnetwork.com", "disneychannel.com", "boomerang.com", "adultswim.com", "comedycentral.com", "mtv.com", "vh1.com", "bravo.com", "eonline.com",  
"tntdrama.com", "tbs.com", "truetv.com", "foodnetwork.com", "hgtv.com", "travelchannel.com", "diynetwork.com", "cookingchanneltv.com", "discovery.com", "animalplanet.com",  
"history.com", "aetv.com", "lifetime.com", "hallmarkchannel.com", "syfy.com", "usanetwork.com", "amc.com", "bbcamerica.com", "ifc.com", "sundancetv.com",  
"bet.com", "own.tv", "oprah.com", "vh1.com", "mtv.com", "cmt.com", "gacfamily.com", "up.tv", "inspanol.com", "telemundo.com",  
"univision.com", "estrellatv.com", "azteca.com", "tvazteca.com", "lasestrellas.tv", "canalestrellas.com", "telefe.com", "eltrece.com", "americatv.com", "atresplayer.com",  
"rtve.es", "antena3.com", "lasexta.com", "telecinco.es", "cuatro.com", "mitele.es", "movistarplus.es", "plus.es", "orange.es", "vodafone.es",  
"yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com",  
"masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com",  
"pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com",  
"simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es",  
"jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com",  
"ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es",  
"vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es",  
"orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es",  
"movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es",  
"yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com",  
"masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com",  
"pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com",  
"simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es",  
"jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com",  
"ono.es", "vodafone.es", "orange.es", "movistar.es", "pornhub.com","yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es",  
"vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es",  
"orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es",  
"movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es",  
"yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com",  
"masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com",  
"pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com",  
"simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es",  
"jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com",  
"ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es",  
"vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es",  
"orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es",  
"movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es",  
"yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com",  
"masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com",  
"pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com",  
"simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es",  
"jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com",  
"ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es",  
"vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es",  
"orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es",  
"movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es",  
"yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com",  
"masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com",  
"pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com",  
"simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es",  
"jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com",  
"ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es",  
"vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es",  
"orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es",  
"movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es",  
"yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com",  
"masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com",  
"pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com",  
"simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es",  
"jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com",  
"ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es",  
"vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es",  
"orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es",  
"movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es",  
"yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com",  
"masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com",  
"pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com",  
"simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es",  
"jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com",  
"ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es",  
"vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es",  
"orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es",  
"movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es",  
"yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com",  
"masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com",  
"pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com",  
"simyo.es", "jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es",  
"jazztel.com", "ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com",  
"ono.es", "vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es",  
"vodafone.es", "orange.es", "movistar.es", "yoigo.com", "masmovil.com", "pepephone.com", "simyo.es", "jazztel.com", "ono.es", "vodafone.es"]

@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()
    url = data.get('url', '').lower()

    if not url:
        return jsonify({'error': 'No URL provided'}), 400

    # Basic logic for demo: mark as safe if known domain is found
    is_safe = any(domain in url for domain in SAFE_DOMAINS)
    prediction = 1 if is_safe else 0

    return jsonify({'prediction': prediction})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
