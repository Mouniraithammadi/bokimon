## Install
* clone the project `git clone https://github.com/Mouniraithammadi/ELasticHash.git`
*  Go to project directory `cd ELasticHash`
* install the requirements `pip -r requirements.txt`

## Custom image dataset


* Go to app directory `cd dh`
* Download the model and unpack `./get_model.sh`
* (way 1)copy the images to this directory of the images `ELASTIC/dh/images/`
* Start containers `docker-compose up -d`
* Wait until you see a json text in this URL [localhost:9200](http://localhost:9200) or use the machine address IP with `:9200` 
* If the elasticsearch container won't start it is probably a permissions issue: `sudo chown 1000:1000 -R dh/elasticsearch/data/`
* run `docker exec dh_app /tools/import_dir.sh`
* For a simple search go to [localhost](http://localhost)
* For using the API  `http://localhost/api` see the file `api_test.py`  for more details of using the API 

## Help
* if the file `images.zip` is so big, you can use way 2
* (way 2) download the images and prepare them for the elastic search :
 - run `python download.py` to download the images and save them in images folder
 - run `python remove_background.py` to add the same images but without backgrounds for more search performance
# Note 
 the `images.zip` is the same files that were downloaded in the way 2
 "If you have any problems or issues, please feel free to ask."
