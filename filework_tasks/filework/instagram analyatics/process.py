import csv
file_path="python-works/instagram analyatics/Instagram_Analytics.csv"
fr=open(file_path,"r")
reader=csv.DictReader(fr)
data=[row for row in reader]
#print raw data
print(data)
print(len(data))

likes = [int(l.get("likes")) for l in data] 
print(likes)
#print max likes
max_like = max(likes)  
print(max_like)
#print media_type
media_type=[int(m.get("media_type")) for m in data ]
print(media_type)
#print min of media type
min_media_type=min(media_type)
print(min_media_type)
#print total likes for beauty
beauty = [b.get("likes") for b in data if b.get("content_catagory") == "beauty"]
print(beauty)
#print total likes for technology
technology=[t.get("likes") for t in data if t.get ("content_catagory")=="Technology"]
print(technology)
#print folllowers gained
music=[m.get("followers_gained") for m in data if m.get("content_catagory"=="Music")]
print(music)
#most traffic followers
followers=[int(f.get("followers_gained")) for f in data ]
max_followers=max(followers)
#followers gained for food
food=[f.get("followers_gained") for f in data if f.get("content_catagory"=="Food")]
print(food)
#catagory with highest reach
reach=[r.get("reach") for r in data]
max_reach=max(reach)



