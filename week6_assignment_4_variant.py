def calculate_ppg(points_list):
    if  len(points_list):
        return 0.0
    total_points=sum(points_list)
    number_of_games=len(points_list)
    average=total_points/number_of_games
    return average
def find_mvp(player_stats):
    player_id=[]
    for i in player_stats:
            player_id.append((i[0],sum(i[2])))
           
    player_id.sort()   
    highest_score=0
    player_name=''

    for i in player_id:
        if highest_score < i[1]:
            highest_score=i[1]
            player_name=i[0]
    return [player_name]       
        
def get_players_from_team(player_stats, team_name):
    matching_player_stats=[]
    for p in player_stats:
         if p[1] ==team_name:
           matching_player_stats.append(p[0])
    return sorted (matching_player_stats)   

def get_team_scoring_summary(player_stats):
    unique_players=[]
    for player in player_stats:
        if player[1] not in unique_players:
            unique_players.append(player[1])

    scores=[]
    combined=[]
    for player in unique_players:
        score=0                
        for sum_of_scores in  player_stats:
            if player in sum_of_scores:
                score+=sum(sum_of_scores[2])
        scores.append(score)
        combined.append((player ,score))
    combined.sort()
    return combined    
 
def analyze_player_stats(player_stats):
    calculation=calculate_ppg(player_stats)
    highest=find_mvp(player_stats)
    team_players=get_players_from_team(player_stats, 'Lakers')
    score_summary=get_team_scoring_summary(player_stats)

    return (highest,team_players,score_summary)
player_stats = [
    ('LeBron', 'Lakers', [30, 25, 35]),
    ('Curry', 'Warriors', [32, 28, 27]),
    ('Davis', 'Lakers', [22, 26, 20]),
    ('Tatum', 'Celtics', [28, 29, 31])
]

print(analyze_player_stats(player_stats)) 