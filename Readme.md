Faqrudeen Faizan Z - Devops - Capstone

GitHub link - https://github.com/Faizan425/Devops-Capstone

Project set up 
![project setup](screenshots/image.png)

Final project structure

![project-structure](screenshots/image-99.png)

Commands:

 1.git branch -m main

 2.git remote add origin git@github.com:Faizan425/Devops-Capstone.git

 3.touch faqrudeen_faizan_z-devops-capstone.md


Question 1:

 1.1 Creating workspace:

 ![Jira workspace](screenshots/image-2.png)

 1.2 Creating Epic

 ![creating epic](screenshots/image-3.png)

 1.3 Setting priority level

 ![setting-priority level](screenshots/image-4.png)

 1.4 Creating stories

 ![Creating 6 stories](screenshots/image-5.png)

 1.5 Assigning story points

 ![story points](screenshots/image-6.png)

 1.6 adding stories to backlog

 ![backlog](screenshots/image-7.png)

 1.7 Starting sprint

 ![sprint start](screenshots/image-8.png)

 1.8 Sprint progression

 ![sprint progress](screenshots/image-9.png)


Question-2

 2.1-Docker details:

  Docker Version:
  ![docker version and info](screenshots/image-10.png)

  Docker info:

  ![docker infor](screenshots/image-11.png)

  Commands:

  -docker ps

  -docker version

  -docker info

 2.2 Running Nginx container 

   starting container:

   ![nginx container start](screenshots/image-12.png)

   Nginx container:

   ![container output](screenshots/image-13.png)

    Command: docker run -d --name web-test -p 8081:80 nginx

 2.3 Listing containers:

 ![listing containers](screenshots/image-14.png)

  Commands:
    1.docker ps

    2.docker ps -a

 2.4 Container logs:

 ![viewing logs](screenshots/image-15.png)


 Commands:

   1.docker logs web-test

 2.5 Opening a shell inside container:

 ![shell in container](screenshots/image-16.png)

  Commands:

   1.docker exec -it web-test sh

 2.6 Inspecting docker container ip address

   Docker IP address:

   ![container ip address](screenshots/image-17.png)

   Command:

     1.docker inspect web-test

 2.7 Restarting and removing container

   Stop container:
   
   ![stopped containers](screenshots/image-18.png)

   Commands:

     1.docker stop web-test
     
     2.docker ps -a

   Re-start and stop container:

   ![restart and stop](screenshots/image-19.png)


    Commands:
     
     1. docker start web-test

     2. docker ps

     3. docker stop web-test

     4. docker ps -a

     5. docker restart web-test

     6. docker rm web-test

    Explanations:
     Difference between docker image and container

     image:
      Used to create containers, it is a read only template file 
     
     Containers :
      It is a running instance of an image , used to execute / deploy applications

 Question - 3:

   3.1 Pulling images

   ![pulling docker images](screenshots/image-20.png)

   3.2 Comparing image sizes

   ![image size python](screenshots/image-21.png)

   3.3 Viewing image digest

   ![image digest](screenshots/image-22.png)

   3.4 Pulling image by digest

   ![pulling image by image digest](screenshots/image-23.png)
    
   Commands:
     1. docker pull python:3.12-slim

     2. docker pull nginx:alpine
     
     3. docker pull python:3.12

     4. docker images

     5. docker images python

     6.DIGEST=$(docker image inspect --format='{{index .RepoDigests 0}}' python:3.12-slim)

     7. docker pull "$DIGEST"

   Explanation:
    Difference Between python:3.12 and python:3.12-slim

     Slim image contains fewer additional packages making it easier to pull and run 

    Latest tag

     The latest tag can point to different image versions over time. This may introduce unexpected changes and cause unexpected version incompatibilities


 Question - 4:

  4.1 Dockerfile
    
  ![dockerfile](screenshots/image-26.png)

  4.2 dockerignore file

  ![dockerignore](screenshots/image-25.png)

  4.3 Building docker image

   ![building image](screenshots/image-24.png)

   ![image](screenshots/image-27.png)

  4.4 Running and testing

   ![testing image](screenshots/image-28.png)

   ![non-root user](screenshots/image-29.png)

   ![rmoving](screenshots/image-30.png)

  4.5 Modifying code and building 
    ![modified](screenshots/image-31.png)

   ![built](screenshots/image-32.png)

  4.6 Testing modified image
    ![testing](screenshots/image-33.png)

  4.7 Pushing image to docker hub 
    ![pushing image](screenshots/image-34.png)

   ![docker hub](screenshots/image-35.png)

    docker hub link: https://hub.docker.com/r/faizan256/hello-app?uuid=2747E7B2-73CE-4493-924A-B0C49FD7B40E

   Commands:
     1. docker build --progress=plain -t hello-app:v1 .

     2. docker images hello-app

     3. docker run -d --name hello-v1 -p 5000:5000 hello-app:v1
     
     4.docker stop hello-v1
     
     5.docker rm hello-v1

     6. docker build --progress=plain -t hello-app:v2 .

     7. docker run -d --name hello-v2 -p 5000:5000 hello-app:v2

     8. docker login

     9. docker tag hello-app:v2 faizan256/hello-app:v2

     10. docker push faizan256/hello-app:v2

 Question- 5

   5.1 Volume inspection

   ![volumes](screenshots/image-36.png)

   5.2 Running application with volume

   ![running with volume](screenshots/image-37.png)

   5.3 Data persistence

   ![data persistence](screenshots/image-38.png)

   5.4 Demo of bind mount

   ![bind mount demo](screenshots/image-39.png)



   Commands:
     1. docker volume create hello-data

     2. docker volume ls

     3. docker volume inspect hello-data

     4. docker run -d --name hello-volume  -p 5000:5000  -v hello-data:/data  hello-app:v2

     5. docker stop hello-volume

     6. docker rm hello-volume

     7. echo "Original content" > bind-demo.txt

     8. docker run -d --name bind-test  -v "$PWD:/project" python:3.12-slim sleep infinity

     9. docker exec bind-test cat /project/bind-demo.txt

     10. echo "Updated content from host" > bind-demo.txt

  Explanation:
    Named volumes vs Bind mounts

     Named volumes:
      
      Named volumes are maintained by docker and identified using volume name and more portable
    
    Bind mounts:

     Managed using the host filesystem , they are less portable as they depend on the host filesystem

 Question - 6

  6.1 Create custom network 

   ![custom network](screenshots/image-40.png)

  6.2 Running 2 containers on the same network

  ![multiple containers on one network](screenshots/image-41.png)

  6.3 Communication between container

   ![communication](screenshots/image-42.png)

  6.4 Inspect network and ip addresses 

   ![container ip](screenshots/image-43.png)

  6.5 Using default bridge network

   ![bridge network and error](screenshots/image-44.png)

   
 
    Commands:

     1. docker network create --driver bridge hello-net

     2. docker network ls

     3. docker run -d --name web1 --network hello-net hello-app:v2

     4. docker run -d --name web2 --network hello-net hello-app:v2

     5. docker ps

     6. docker exec web2 python -c "import urllib.request; print(urllib.request.urlopen('http://web1:5000').read().decode())"

     7. docker network inspect hello-net

     8. docker stop web1 , web2 ; docker rm web1 , web2

     9. docker run -d --name web1 --network bridge hello-app:v2

     10. docker run -d --name web2 --network bridge hello-app:v2

    Explanation
     Name resolution failure in bridge network:
      Bridge network doesn't provide automatic DNS resolution so name resolution fails,
      user defined networks provide DNS resolution.

 Question 7

 7.1 .env file

   ![env file](screenshots/image-45.png)
 
 7.2 Docker compose file

  ![compose file](screenshots/image-46.png)

  7.3 start compose
   ![config](screenshots/image-47.png)

   ![compose build](screenshots/image-48.png)

 7.4 status logs

 ![logs](screenshots/image-49.png)

 7.5 Testing services

  ![testing](screenshots/image-50.png)

  7.6 Clean-up

   ![clean-up](screenshots/image-51.png)

   Commands

     1. nano .env

     2. nano docker-compose.yml

     3. docker compose config

     4. docker compose up -d --build

     5. docker compose ps

     6. docker compose logs --tail=20

     7. curl http://localhost:5000;5003

     8. docker compose down

     9. docker volume ls

 Question - 8

   8.1 starting minikube and kubernetes

   ![start](screenshots/image-52.png)

   8.2 Cluster info

   ![cluster info](screenshots/image-53.png)

   8.3 namespace

   ![namespace](screenshots/image-54.png)

   8.4 Loading image

   ![image](screenshots/image-55.png)

    Commands
      1. minikube start --driver=docker

      2. minikube status

      3. kubectl cluster-info

      4. kubectl get nodes

      5. kubectl get pods -n kube-system

      6. kubectl create namespace capstone

      7. kubectl get namespaces

      8. kubectl config set-context --current --namespace=capstone

      9. minikube image load hello-app:v2

      10. minikube image ls | grep hello-app

    Explanation:
     
     Kubernetes and minikube

     API server: receives and processes API requests

     etcd: Distributed key-value store

     Scheduler: Assigning node for pods

     Kubelet: Ensure container in nodes are running properly

 Question - 9

 9.1 Creating Deployments 
   
   ![deployments](screenshots/image-56.png)

 9.2 Creating services

  ![services](screenshots/image-57.png)
 
 9.3 Deploying application

  ![deploying application](screenshots/image-58.png)
    
 9.4 Accessing application
  ![application access](screenshots/image-59.png)

 9.5 Scaling replica sets

  ![replica set](screenshots/image-60.png)

 9.6 self-healing
  ![healing](screenshots/image-61.png)

  ![rollout](screenshots/image-62.png)

 9.7 rolling update 

  ![rolling update](screenshots/image-63.png)

  ![replica set](screenshots/image-64.png)

 9.8 rolling-back the deployment

   ![undo](screenshots/image-65.png)

    Commands

     1. nano 

     2. kubectl apply -f deployment.yaml

     3. kubectl apply -f service.yaml

     4. kubectl rollout status deployment/hello-app

     5. kubectl get deployments

     6. kubectl get pods

     7. kubectl get services

     8. minikube service hello-app -n capstone --url

     9. kubectl scale deployment hello-app --replicas=4

     10. kubectl rollout status deployment/hello-app

     11. kubectl get pods

     12 kubectl delete pod <name>

     13. minikube image load hello-app:v3

     14. kubectl set image deployment/hello-app hello-app=hello-app:v3

     15. kubectl rollout status deployment/hello-app

     16. kubectl rollout history deployment/hello-app

     17. kubectl get pods

     18. kubectl rollout undo deployment/hello-app

     19. kubectl rollout status deployment/hello-app

     20. kubectl rollout history deployment/hello-app

    
  Note:
   Health probes increase visit counts since they send HTTP requests to the specified endpoint for health check


 Question - 10

  10.1 Creating PVC

  ![pvc](screenshots/image-66.png)

  ![pvc creation](screenshots/image-67.png)

  10.2 config map
   
   ![config map](screenshots/image-68.png)

   ![creating config map](screenshots/image-69.png)

  10.3 scaling deployment

   ![creating](screenshots/image-70.png)

  10.4 updating deployment 

   ![deployment](screenshots/image-71.png)

  10.5 Applying updates

   ![updates](screenshots/image-72.png)

  10.6  test storage

   ![storage](screenshots/image-73.png)

  10.7 Deleting pod to test storage

   ![persistence](screenshots/image-74.png)
  
  10.8 config map

   ![config map](screenshots/image-75.png)

   Commands:  
     1. nano

     2. kubectl apply -f configmap.yaml

     3. kubectl scale deployment hello-app --replicas=1

     4. kubectl rollout status deployment/hello-app

     5. kubectl apply -f deployment.yaml
 
     6. kubectl rollout status deployment/hello-app

     7. kubectl get pods

     8. kubectl get pv,pvc

     9. kubectl get configmap

     10. kubectl exec deployment/hello-app -- python -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000').read().decode())"

     11. kubectl delete pod pod_name

     12. kubectl rollout status deployment/hello-app

     13. kubectl exec deployment/hello-app -- cat /config/message.txt


  Explanation:
   
   EmptyDir vs PVC
    
    emptyDir: provides temporary storage

    PVC: Provides access to persistent storage


 Question - 11

  11.1 Creating inventory

   ![ini file](screenshots/image-76.png)

   ![ping](screenshots/image-77.png)

  11.2 creating deploy.yml

   ![deploy](screenshots/image-78.png)
  
  ![check](screenshots/image-79.png)

  11.3 Playbook run

   ![run](screenshots/image-80.png)

   ![results](screenshots/image-81.png)

  11.4 running again

   ![result](screenshots/image-82.png)

   11.5 Verification

   ![result](screenshots/image-83.png)

    Commands
     1. nano

     2. ansible all -i inventory.ini -m ping

     3. ansible-playbook -i inventory.ini deploy.yml --syntax-check

     4. ansible-playbook -i inventory.ini deploy.yml

     5. docker ps

     6. curl http://localhost:5002

 Question - 12
  
  12.1 - adding python3-venv 

   ![downloads](screenshots/image-84.png)

   ![jenkins](screenshots/image-85.png)
   

   12.2 creating test

   ![test app](screenshots/image-86.png)

   12.3 Jenkinsfile

   ![jenkinsfile](screenshots/image-87.png)

   12.4 adding Jenkinsfile

   ![adding files](screenshots/image-88.png)

   12.5 Jenkins job 

   ![UI](screenshots/image-89.png)

   ![UI](screenshots/image-90.png)

   12.6 Building

   ![build](screenshots/image-91.png)

   ![build](screenshots/image-92.png)

   ![build](screenshots/image-93.png)

   ![build](screenshots/image-94.png)

   12.7 Rebuilding

   ![re-build](screenshots/image-95.png)

   ![re-build](screenshots/image-96.png)

   ![re-build](screenshots/image-97.png)

   ![result](screenshots/image-98.png)