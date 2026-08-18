def get_video_id(url):

    parts = url.split("v=")

    video_id = parts[1].split("&")[0]

    return video_id