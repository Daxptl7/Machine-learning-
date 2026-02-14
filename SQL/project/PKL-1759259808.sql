CREATE TABLE [Team] (
	[TeamID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[Teamname] nvarchar(max) NOT NULL,
	[Coach] nvarchar(max) NOT NULL,
	[HomeCity] nvarchar(max) NOT NULL,
	[Owner] nvarchar(max) NOT NULL,
	PRIMARY KEY ([TeamID])
);

CREATE TABLE [Player] (
	[PlayerID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[Name] nvarchar(max) NOT NULL,
	[DOB] time(7) NOT NULL,
	[Nationality] nvarchar(max) NOT NULL,
	[ROLE] int NOT NULL,
	[TeamId] int NOT NULL,
	PRIMARY KEY ([PlayerID])
);

CREATE TABLE [Season] (
	[SeasonId] int IDENTITY(1,1) NOT NULL UNIQUE,
	[Year] int NOT NULL,
	[startData] date NOT NULL,
	[endDate] date NOT NULL,
	[WinnerTeamID] int NOT NULL,
	PRIMARY KEY ([SeasonId])
);

CREATE TABLE [Stadium] (
	[StadiumID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[StadiumName] nvarchar(max) NOT NULL,
	[City] nvarchar(max) NOT NULL,
	[Capacity] int NOT NULL,
	PRIMARY KEY ([StadiumID])
);

CREATE TABLE [Match] (
	[MatchID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[SeasonID] int NOT NULL,
	[StadiumID] int NOT NULL,
	[MatchDate] date NOT NULL,
	[Team1ID] int NOT NULL,
	[Team2ID] int NOT NULL,
	[WinnerTeamID] int NOT NULL,
	[ScoreTeam1] int NOT NULL,
	[ScoreTeam2] int NOT NULL,
	PRIMARY KEY ([MatchID])
);

CREATE TABLE [PlayerStats] (
	[StatID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[MatchID] int NOT NULL,
	[PlayerID] int NOT NULL,
	[RaidPoints] int NOT NULL,
	[TacklePoints] int NOT NULL,
	[TotalPoints] int NOT NULL,
	PRIMARY KEY ([StatID])
);

CREATE TABLE [TeamStats] (
	[StatID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[SeasonID] int NOT NULL,
	[TeamID] int NOT NULL,
	[MatchesPlayed] int NOT NULL,
	[MatchesWon] int NOT NULL,
	[MatchesLost] int NOT NULL,
	[Points] int NOT NULL,
	[Rank] int NOT NULL,
	PRIMARY KEY ([StatID])
);

CREATE TABLE [Coach] (
	[CoachID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[Name] nvarchar(max) NOT NULL,
	[DOB] date NOT NULL,
	[Nationality] nvarchar(max) NOT NULL,
	[ExperienceYears] int NOT NULL,
	[TeamID] int NOT NULL,
	PRIMARY KEY ([CoachID])
);

CREATE TABLE [Referee] (
	[RefereeID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[Name] nvarchar(max) NOT NULL,
	[Nationality] nvarchar(max) NOT NULL,
	[ExperienceYears] int NOT NULL,
	[MatchID] int NOT NULL,
	PRIMARY KEY ([RefereeID])
);

CREATE TABLE [Sponsorship] (
	[SponsorID] int IDENTITY(1,1) NOT NULL UNIQUE,
	[SponsorName] nvarchar(max) NOT NULL,
	[Industry] nvarchar(max) NOT NULL,
	[TeamID] int NOT NULL,
	[SeasonID] int NOT NULL,
	[Amount] int NOT NULL,
	PRIMARY KEY ([SponsorID])
);


ALTER TABLE [Player] ADD CONSTRAINT [Player_fk5] FOREIGN KEY ([TeamId]) REFERENCES [Team]([TeamID]);
ALTER TABLE [Season] ADD CONSTRAINT [Season_fk4] FOREIGN KEY ([WinnerTeamID]) REFERENCES [Team]([TeamID]);

ALTER TABLE [Match] ADD CONSTRAINT [Match_fk1] FOREIGN KEY ([SeasonID]) REFERENCES [Season]([SeasonId]);

ALTER TABLE [Match] ADD CONSTRAINT [Match_fk2] FOREIGN KEY ([StadiumID]) REFERENCES [Stadium]([StadiumID]);

ALTER TABLE [Match] ADD CONSTRAINT [Match_fk4] FOREIGN KEY ([Team1ID]) REFERENCES [Team]([TeamID]);

ALTER TABLE [Match] ADD CONSTRAINT [Match_fk5] FOREIGN KEY ([Team2ID]) REFERENCES [Team]([TeamID]);

ALTER TABLE [Match] ADD CONSTRAINT [Match_fk6] FOREIGN KEY ([WinnerTeamID]) REFERENCES [Team]([TeamID]);
ALTER TABLE [PlayerStats] ADD CONSTRAINT [PlayerStats_fk1] FOREIGN KEY ([MatchID]) REFERENCES [Match]([MatchID]);

ALTER TABLE [PlayerStats] ADD CONSTRAINT [PlayerStats_fk2] FOREIGN KEY ([PlayerID]) REFERENCES [Player]([PlayerID]);
ALTER TABLE [TeamStats] ADD CONSTRAINT [TeamStats_fk1] FOREIGN KEY ([SeasonID]) REFERENCES [Season]([SeasonId]);

ALTER TABLE [TeamStats] ADD CONSTRAINT [TeamStats_fk2] FOREIGN KEY ([TeamID]) REFERENCES [Team]([TeamID]);
ALTER TABLE [Coach] ADD CONSTRAINT [Coach_fk5] FOREIGN KEY ([TeamID]) REFERENCES [Team]([TeamID]);
ALTER TABLE [Referee] ADD CONSTRAINT [Referee_fk4] FOREIGN KEY ([MatchID]) REFERENCES [Match]([MatchID]);
ALTER TABLE [Sponsorship] ADD CONSTRAINT [Sponsorship_fk3] FOREIGN KEY ([TeamID]) REFERENCES [Team]([TeamID]);

ALTER TABLE [Sponsorship] ADD CONSTRAINT [Sponsorship_fk4] FOREIGN KEY ([SeasonID]) REFERENCES [Season]([SeasonId]);