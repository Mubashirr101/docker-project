### Using docker to deploy [eyedentify](https://github.com/Mubashirr101/EyeDentify)

Steps:
1. Install [docker desktop](https://docs.docker.com/get-started/get-docker/).

2. Copy all the contents from the ['files-for-docker'](files-for-docker/) folder to your local directory. 
    >  (make sure to rename the env example to .env and add your supabase keys)

3. Build the image: `docker build -t eyedentify .`

4. Create and run the container from the image: `docker run -p 10000:10000 --env-file .env eyedentify`

5. Once the container is running the app can be accessed at `localhost:10000`