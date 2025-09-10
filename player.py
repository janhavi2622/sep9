#Player has jersey no , name , runs , wickets and team name. Create getters and setters for all.
class Player:
    sport = "Cricket"

    def __init__(self, jno, n, r, w, tname):
        self.jersey_no = jno
        self.name = n
        self.runs = r
        self.wickets = w
        self.team_name = tname

    # Setters
    def setJerseyNo(self, new_jno):
        self.jersey_no = new_jno

    def setName(self, new_name):
        self.name = new_name

    def setRuns(self, new_runs):
        self.runs = new_runs

    def setWickets(self, new_wickets):
        self.wickets = new_wickets

    def setTeamName(self, new_team):
        self.team_name = new_team

    # Getters
    def getJerseyNo(self):
        return self.jersey_no

    def getName(self):
        return self.name

    def getRuns(self):
        return self.runs

    def getWickets(self):
        return self.wickets

    def getTeamName(self):
        return self.team_name

    @classmethod
    def getSport(cls):
        return cls.sport

    @staticmethod
    def battingAverage(runs, innings):
        if innings == 0:
            return 0
        return runs / innings


p1 = Player(18, "Virat Kohli", 25000, 4, "India")

# Using setters
p1.setRuns(26000)
p1.setTeamName("RCB")

# Using getters
print("Jersey No:", p1.getJerseyNo())     
print("Name:", p1.getName())               
print("Runs:", p1.getRuns())              
print("Wickets:", p1.getWickets())         
print("Team:", p1.getTeamName())          

# Using class and static methods
print("Sport:", Player.getSport())        
print("Batting Average:", Player.battingAverage(26000, 520))  
