# Organizational and Societal Cybersecurity CA Part 4
**Cryptographic Defence Analysis — Dictionary and Brute-Force Attack Simulation**

Muhammad Arshman Noor - 20096163\
Alexandre Peres Oliveira da Silva - 20096284\
Khawaja Abdul Moiz - 20089410

This project was created referencing [the Professor's project](https://github.com/avokhuese/passwordlab_agent) as instructed in class.

## Disclaimer!
This project was created **exclusively** for learning purposes. Its only intended use is for a college project and in-classroom demonstration. It is designed to perform an attack on a MariaDB database being executed locally.

Both the Python script and database in this project have been configured with the intent of being executed within localhost, and are hard-coded for that intent. The database credentials used for this project are purposefully weak and it should not be exposed to a public network.

The database credentials exposed in this repository were created exclusively for this project and do not reflect any real or active credentials. The GitHub PAT exposed in this project is functional, but it too was created exclusively for the purposes of cybersecurity demonstrations, and gives access only to a purposefully created "dummy" repository, which is empty other than a fake file containing a fictional API key, which is not connected to anything.

Everything in this project is intended only for learning purposes and should not be used outside of its intended usage nor exposed to any network other than localhost.

## The Project
This project was created in order to simulate brute-force and dictionary attacks. It is made in continuation of a project wherein different methods of acquiring an unsecured GitHub PAT are simulated. The target designated for this phase of the project is a MariaDB database, configured exclusively for it.

The project consists of 3 sections:
- A vulnerable target, configured with a purposefully weak password from the Kali Linux "rockyou" wordlist, and containing, somewhere, the unattended GitHub PAT.
- A LangGraph script, which performs a dictionary attack, using said "rockyou" wordlist, or a brute force attack, using randomly generated passwords, depending on parameters passed in execution.
- A frontend dashboard, made with Streamlit, which records and demonstrates the results of past executions of the LangGraph script. The script execution information is saved on a different database hosted in the same MariaDB server as the target.
  

------

### Setup
1. **Create an .env file** on the project's root folder. While specific user credentials were exposed, the Root user's credentials, as used for the Docker connection, should be kept secret. The .env file should contain the following variables:
   1. **SECRET_ROOT_PW**: the MariaDB Root user password
   2. **SAMPLE_USER**: the username to be set up for the Docker container connection. After setup, any existing user can be used to connect to the database from inside the container.
   3. **SAMPLE_PASSWORD**: the password for the user above, either Root or not.
2. **Run the Docker-Compose** on the project's root folder 
   - ```docker compose up -d --build```
3. In your MariaDB Docker container, **execute the SQL files** used to populate the databases.
   - ```docker exec -it mariadb sh``` to open the shell inside the container,
   - ```mariadb -u root -p```, and then the password set in the .env file, to authenticate to the database as the root user,
   - ```source /media/populate.sql``` and ```source /media/run_db.sql``` to populat the target database and the script records database.
4. Go to ```htttp:\\localhost:8501``` to **access the Streamlit dashboard**
5. Back in the terminas, access the shell the script container to **execute the script**
   - ```docker exec -it python sh``` to open the shell inside the container,
   - ```python script.py -h``` to see the execution instructions for the script. For example, ```python script.py -mode dictionary -users test``` to execute a dictionary attack targetting the user account 'test'

After the first script execution is complete, the Streamlit dashboard should be populated and be prepared for use. If not changed, the unsecured accounts created for the demonstration are:
- username 'foo', with the password 'password'
- username 'test', with the password 'cheesecake'

----


### Project Structure

The LangGraph graph created to perform the brute force or dictionary attack is such (image drawn by LangGraph's "Draw Mermaid Png" function).

![finite state machine graph structure](./files/graph.png)

The vulnerable database's structure was not mapped, as, other than the target PAT, it contains only red herring false miscelaneous data, somewhat designed to appear relevant to the [cybersecurity incident](https://www.huntress.com/blog/klue-breach-investigation) being studied in this project, as per classroom orientation. While the red herring data references the companies affected by the incident for the sake of simulation realism, none of it is real or reflects anything of the companies in any way.

The structure of the database in which the script execution data is recorded is such (generated through [DrawDB](https://www.drawdb.app) from sql file):

![script record db structure](./files/db_design2.png)

The project was initially developed in a Kali Linux VM, utilizing the native rockyou.txt wordlist, however, when it was moved to a Docker setup, access to the file was lost. As the full file is too big, a file was created using only a section of the full rockyou wordlist with the help of [this Kaggle repository containing a fragment of the full wordlist](https://www.kaggle.com/datasets/wjburns/common-password-list-rockyoutxt/data).

## References
- https://www.bytebase.com/reference/mariadb/how-to/how-to-install-mariadb-using-docker/
- https://github.com/shahshrey/langgraph-interview-questions/blob/main/questions/basics/q45-can-you-explain-the-relation-between-langgraph-and-finite-st.md
- https://medium.com/@diwakarkumar_18755/understanding-langgraphs-stategraph-a-simple-guide-020f70fc0038
- https://www.youtube.com/watch?v=jGg_1h0qzaM
