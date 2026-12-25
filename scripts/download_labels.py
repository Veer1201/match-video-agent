from SoccerNet.Downloader import SoccerNetDownloader

DATA_DIR = "data/SoccerNet"

downloader = SoccerNetDownloader(LocalDirectory=DATA_DIR)
downloader.downloadGames(files=["Labels-v2.json"], split=["train", "valid", "test"])
