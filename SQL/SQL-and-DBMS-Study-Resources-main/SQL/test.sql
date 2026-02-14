select t.TeamName from team t
join MatchDATA m on m.Team1ID=t.teamid
join Sponsorship s on s.TeamID=t.teamid
where s.SponsorID is NULL;
