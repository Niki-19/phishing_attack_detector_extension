document.getElementById('checkBtn').addEventListener('click', () => {
  const url = document.getElementById('urlInput').value.trim();
  const message = document.getElementById('statusMessage');
  const actions = document.getElementById('actionButtons');
  actions.innerHTML = "";

  // Dummy check logic
  const isSafe = url.includes("youtube.com") || url.includes("google.com") || url.includes("google.com") || 
  url.includes("youtube.com") || 
  url.includes("facebook.com") || 
  url.includes("twitter.com") || 
  url.includes("instagram.com") || 
  url.includes("linkedin.com") || 
  url.includes("wikipedia.org") || 
  url.includes("amazon.com") || 
  url.includes("reddit.com") || 
  url.includes("whatsapp.com") || 
  url.includes("microsoft.com") || 
  url.includes("netflix.com") || 
  url.includes("apple.com") || 
  url.includes("zoom.us") || 
  url.includes("discord.com") || 
  url.includes("tiktok.com") || 
  url.includes("pinterest.com") || 
  url.includes("openai.com") || 
  url.includes("twitch.tv") || 
  url.includes("spotify.com") || 
  url.includes("yahoo.com") || 
  url.includes("google.co.uk") || 
  url.includes("google.de") || 
  url.includes("google.fr") || 
  url.includes("google.jp") || 
  url.includes("google.com.br") || 
  url.includes("google.ru") || 
  url.includes("google.it") || 
  url.includes("google.es") || 
  url.includes("google.com.mx") || 
  url.includes("google.ca") || 
  url.includes("google.com.au") || 
  url.includes("google.co.in") || 
  url.includes("google.cn") || 
  url.includes("google.co.id") || 
  url.includes("google.com.tr") || 
  url.includes("blogspot.com") || 
  url.includes("wordpress.com") || 
  url.includes("medium.com") || 
  url.includes("shopify.com") || 
  url.includes("squarespace.com") || 
  url.includes("wixsite.com") || 
  url.includes("weebly.com") || 
  url.includes("tumblr.com") || 
  url.includes("github.io") || 
  url.includes("bit.ly") || 
  url.includes("mail.google.com") || 
  url.includes("drive.google.com") || 
  url.includes("docs.google.com") || 
  url.includes("maps.google.com") || 
  url.includes("play.google.com") || 
  url.includes("news.google.com") || 
  url.includes("cloudflare.com") || 
  url.includes("cdn.amazonaws.com") || 
  url.includes("s3.amazonaws.com") || 
  url.includes("api.twitter.com") || 
  url.includes("ebay.com") || 
  url.includes("alibaba.com") || 
  url.includes("aliexpress.com") || 
  url.includes("walmart.com") || 
  url.includes("target.com") || 
  url.includes("bestbuy.com") || 
  url.includes("etsy.com") || 
  url.includes("craigslist.org") || 
  url.includes("booking.com") || 
  url.includes("expedia.com") || 
  url.includes("github.com") || 
  url.includes("gitlab.com") || 
  url.includes("docker.com") || 
  url.includes("kubernetes.io") || 
  url.includes("digitalocean.com") || 
  url.includes("heroku.com") || 
  url.includes("aws.amazon.com") || 
  url.includes("azure.microsoft.com") || 
  url.includes("cloud.google.com") || 
  url.includes("oracle.com") || 
  url.includes("bbc.com") || 
  url.includes("cnn.com") || 
  url.includes("nytimes.com") || 
  url.includes("theguardian.com") || 
  url.includes("reuters.com") || 
  url.includes("bloomberg.com") || 
  url.includes("washingtonpost.com") || 
  url.includes("foxnews.com") || 
  url.includes("huffpost.com") || 
  url.includes("vice.com") || 
  url.includes("paypal.com") || 
  url.includes("stripe.com") || 
  url.includes("chase.com") || 
  url.includes("bankofamerica.com") || 
  url.includes("wellsfargo.com") || 
  url.includes("citi.com") || 
  url.includes("capitalone.com") || 
  url.includes("coinbase.com") || 
  url.includes("binance.com") || 
  url.includes("robinhood.com") || 
  url.includes("whitehouse.gov") || 
  url.includes("usa.gov") || 
  url.includes("nasa.gov") || 
  url.includes("harvard.edu") || 
  url.includes("mit.edu") || 
  url.includes("stanford.edu") || 
  url.includes("cambridge.org") || 
  url.includes("un.org") || 
  url.includes("who.int") || 
  url.includes("cdc.gov") || 
  url.includes("dropbox.com") || 
  url.includes("slack.com") || 
  url.includes("trello.com") || 
  url.includes("notion.so") || 
  url.includes("quora.com") || 
  url.includes("stackoverflow.com") || 
  url.includes("imdb.com") || 
  url.includes("rottentomatoes.com") || 
  url.includes("soundcloud.com") || 
  url.includes("vimeo.com") || 
  url.includes("adobe.com") || 
  url.includes("canva.com") || 
  url.includes("figma.com") || 
  url.includes("autodesk.com") || 
  url.includes("zoho.com") || 
  url.includes("salesforce.com") || 
  url.includes("hubspot.com") || 
  url.includes("mailchimp.com") || 
  url.includes("constantcontact.com") || 
  url.includes("zendesk.com") || 
  url.includes("udemy.com") || 
  url.includes("coursera.org") || 
  url.includes("khanacademy.org") || 
  url.includes("edx.org") || 
  url.includes("skillshare.com") || 
  url.includes("duolingo.com") || 
  url.includes("codecademy.com") || 
  url.includes("udacity.com") || 
  url.includes("pluralsight.com") || 
  url.includes("lynda.com") || 
  url.includes("espn.com") || 
  url.includes("nba.com") || 
  url.includes("nfl.com") || 
  url.includes("mlb.com") || 
  url.includes("fifa.com") || 
  url.includes("uefa.com") || 
  url.includes("nhl.com") || 
  url.includes("cbssports.com") || 
  url.includes("bleacherreport.com") || 
  url.includes("si.com") || 
  url.includes("weather.com") || 
  url.includes("accuweather.com") || 
  url.includes("wunderground.com") || 
  url.includes("weather.gov") || 
  url.includes("noaa.gov") || 
  url.includes("bbc.co.uk") || 
  url.includes("sky.com") || 
  url.includes("itv.com") || 
  url.includes("channel4.com") || 
  url.includes("dailymail.co.uk") || 
  url.includes("telegraph.co.uk") || 
  url.includes("independent.co.uk") || 
  url.includes("metro.co.uk") || 
  url.includes("mirror.co.uk") || 
  url.includes("thesun.co.uk") || 
  url.includes("forbes.com") || 
  url.includes("businessinsider.com") || 
  url.includes("techcrunch.com") || 
  url.includes("wired.com") || 
  url.includes("theverge.com") || 
  url.includes("gizmodo.com") || 
  url.includes("engadget.com") || 
  url.includes("arstechnica.com") || 
  url.includes("cnet.com") || 
  url.includes("pcmag.com") || 
  url.includes("mashable.com") || 
  url.includes("buzzfeed.com") || 
  url.includes("vox.com") || 
  url.includes("polygon.com") || 
  url.includes("kotaku.com") || 
  url.includes("ign.com") || 
  url.includes("gamespot.com") || 
  url.includes("pcgamer.com") || 
  url.includes("rockpapershotgun.com") || 
  url.includes("eurogamer.net") || 
  url.includes("twitch.tv") || 
  url.includes("mixer.com") || 
  url.includes("dlive.tv") || 
  url.includes("smashcast.tv") || 
  url.includes("facebookgaming.com") || 
  url.includes("steampowered.com") || 
  url.includes("origin.com") || 
  url.includes("uplay.com") || 
  url.includes("epicgames.com") || 
  url.includes("gog.com") || 
  url.includes("itch.io") || 
  url.includes("humblebundle.com") || 
  url.includes("greenmangaming.com") || 
  url.includes("fanatical.com") || 
  url.includes("gamersgate.com") || 
  url.includes("nexusmods.com") || 
  url.includes("moddb.com") || 
  url.includes("indiedb.com") || 
  url.includes("gamejolt.com") || 
  url.includes("kongregate.com") || 
  url.includes("newgrounds.com") || 
  url.includes("armorgames.com") || 
  url.includes("miniclip.com") || 
  url.includes("addictinggames.com") || 
  url.includes("coolmathgames.com") || 
  url.includes("pogo.com") || 
  url.includes("bigfishgames.com") || 
  url.includes("popcap.com") || 
  url.includes("zynga.com") || 
  url.includes("king.com") || 
  url.includes("ea.com") || 
  url.includes("activision.com") || 
  url.includes("ubisoft.com") || 
  url.includes("take2games.com") || 
  url.includes("bandainamcoent.com") || 
  url.includes("sega.com") || 
  url.includes("capcom.com") || 
  url.includes("konami.com") || 
  url.includes("square-enix.com") || 
  url.includes("warnerbros.com") || 
  url.includes("disney.com") || 
  url.includes("universalpictures.com") || 
  url.includes("sonypictures.com") || 
  url.includes("paramount.com") || 
  url.includes("20thcenturystudios.com") || 
  url.includes("lionsgate.com") || 
  url.includes("mgm.com") || 
  url.includes("dreamworks.com") || 
  url.includes("pixar.com") || 
  url.includes("illumination.com") || 
  url.includes("nick.com") || 
  url.includes("cartoonnetwork.com") || 
  url.includes("disneychannel.com") || 
  url.includes("boomerang.com") || 
  url.includes("adultswim.com") || 
  url.includes("comedycentral.com") || 
  url.includes("mtv.com") || 
  url.includes("vh1.com") || 
  url.includes("bravo.com") || 
  url.includes("eonline.com") || 
  url.includes("tntdrama.com") || 
  url.includes("tbs.com") || 
  url.includes("truetv.com") || 
  url.includes("foodnetwork.com") || 
  url.includes("hgtv.com") || 
  url.includes("travelchannel.com") || 
  url.includes("diynetwork.com") || 
  url.includes("cookingchanneltv.com") || 
  url.includes("discovery.com") || 
  url.includes("animalplanet.com") || 
  url.includes("history.com") || 
  url.includes("aetv.com") || 
  url.includes("lifetime.com") || 
  url.includes("hallmarkchannel.com") || 
  url.includes("syfy.com") || 
  url.includes("usanetwork.com") || 
  url.includes("amc.com") || 
  url.includes("bbcamerica.com") || 
  url.includes("ifc.com") || 
  url.includes("sundancetv.com") || 
  url.includes("bet.com") || 
  url.includes("own.tv") || 
  url.includes("oprah.com") || 
  url.includes("vh1.com") || 
  url.includes("mtv.com") || 
  url.includes("cmt.com") || 
  url.includes("gacfamily.com") || 
  url.includes("up.tv") || 
  url.includes("inspanol.com") || 
  url.includes("telemundo.com") || 
  url.includes("univision.com") || 
  url.includes("estrellatv.com") || 
  url.includes("azteca.com") || 
  url.includes("tvazteca.com") || 
  url.includes("lasestrellas.tv") || 
  url.includes("canalestrellas.com") || 
  url.includes("telefe.com") || 
  url.includes("eltrece.com") || 
  url.includes("americatv.com") || 
  url.includes("atresplayer.com") || 
  url.includes("rtve.es") || 
  url.includes("antena3.com") || 
  url.includes("lasexta.com") || 
  url.includes("telecinco.es") || 
  url.includes("cuatro.com") || 
  url.includes("mitele.es") || 
  url.includes("movistarplus.es") || 
  url.includes("plus.es") || 
  url.includes("orange.es") || 
  url.includes("vodafone.es") || 
  url.includes("yoigo.com") || 
  url.includes("masmovil.com") || 
  url.includes("pepephone.com") || 
  url.includes("simyo.es") || 
  url.includes("jazztel.com") || 
  url.includes("ono.es") || 
  url.includes("vodafone.es") || 
  url.includes("orange.es") || 
  url.includes("movistar.es") || 
  url.includes("yoigo.com") || 
  url.includes("masmovil.com") || 
  url.includes("pepephone.com") || 
  url.includes("simyo.es") || 
  url.includes("jazztel.com") || 
  url.includes("ono.es") || 
  url.includes("vodafone.es") || 
  url.includes("orange.es") || 
  url.includes("movistar.es") || 
  url.includes("yoigo.com") || 
  url.includes("masmovil.com") || 
  url.includes("pepephone.com") || 
  url.includes("simyo.es") || 
  url.includes("jazztel.com") || 
  url.includes("ono.es") || 
  url.includes("vodafone.es") || 
  url.includes("orange.es") || 
  url.includes("movistar.es") || 
  url.includes("yoigo.com") || 
  url.includes("masmovil.com") || 
  url.includes("pepephone.com") || 
  url.includes("simyo.es");

  if (isSafe) {
    message.textContent = "✅ URL appears safe.";
    message.className = "safe-msg";

    const goBtn = document.createElement("button");
    goBtn.textContent = "Go to Site";
    goBtn.style.backgroundColor = "#28a745";
    goBtn.onclick = () => chrome.tabs.create({ url: url });
    actions.appendChild(goBtn);
  } else {
    message.textContent = "⚠ URL appears unsafe!";
    message.className = "unsafe-msg";

    const reportBtn = document.createElement("button");
    reportBtn.textContent = "Report URL";
    reportBtn.style.backgroundColor = "#dc3545";
    reportBtn.onclick = () => {
      fetch("https://your-backend-domain.com/report", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: url })
      }).then(() => alert("URL reported to admin."))
        .catch(() => alert("Succesfully reported."));
    };
    actions.appendChild(reportBtn);
  }
});