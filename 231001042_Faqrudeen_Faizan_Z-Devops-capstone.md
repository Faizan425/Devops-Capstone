Faqrudeen Faizan Z - Devops - Capstone

GitHub link - https://github.com/Faizan425/Devops-Capstone

Project set up 
![project setup](screenshots/image.png)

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

    