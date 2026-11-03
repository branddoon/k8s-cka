## Working with entrypoint,CMD in docker

#### Initial steps

##### 1. Build image with docker

- docker run . -t exercise-1:1.0.1


#### Practice 

##### 1. Sustitution of entrypoint/CMD by docker run (This will execute another python file)

docker run --entrypoint "python" exercise-1:1.0.1 ../tmp/tst.py

##### 2. Validate SIGTERM execution 

docker run exercise-1:1.0.1
docker stop ${CONTAINER_ID}


