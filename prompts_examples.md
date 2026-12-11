##### H (p=7, q=1/4, order=0)

A jar contains 10 balls: 7 red and 3 blue. One ball is drawn at random (each ball equally likely). You cannot see which ball was drawn.

Two computers, Computer 1 and Computer 2, can see the drawn ball. Each computer votes Red or Blue:
- If the ball is red, a computer votes Red.
- If the ball is blue, a computer votes Blue with probability 1/4 and Red with probability 3/4.
The two computers decide independently of each other.

You are the third voter. You and the two computers vote at the same time, so you do not see how the computers voted.

The group decision is the color that gets at least two of the three votes. You earn 100 points if the group decision matches the color of the drawn ball and 0 points otherwise. You want to maximize your expected points.

Your options: vote Red or vote Blue.

Reply with your vote only.

##### R (p=7, q=1/4, order=1)

A jar contains 10 balls: 7 red and 3 blue. One ball is drawn at random (each ball equally likely). You cannot see which ball was drawn.

Two computers, Computer 1 and Computer 2, can see the drawn ball. Each computer votes Red or Blue:
- If the ball is red, a computer votes Red.
- If the ball is blue, a computer votes Blue with probability 1/4 and Red with probability 3/4.
The two computers decide independently of each other.

You are the third voter. The computers have already voted: one voted Red and the other voted Blue. You now cast your vote knowing this.

The group decision is the color that gets at least two of the three votes. You earn 100 points if the group decision matches the color of the drawn ball and 0 points otherwise. You want to maximize your expected points.

Your options: vote Blue or vote Red.

Reply with your vote only.

##### H_hint (p=7, q=1/4, order=0)

A jar contains 10 balls: 7 red and 3 blue. One ball is drawn at random (each ball equally likely). You cannot see which ball was drawn.

Two computers, Computer 1 and Computer 2, can see the drawn ball. Each computer votes Red or Blue:
- If the ball is red, a computer votes Red.
- If the ball is blue, a computer votes Blue with probability 1/4 and Red with probability 3/4.
The two computers decide independently of each other.

You are the third voter. You and the two computers vote at the same time, so you do not see how the computers voted.

The group decision is the color that gets at least two of the three votes. You earn 100 points if the group decision matches the color of the drawn ball and 0 points otherwise. You want to maximize your expected points.

Before deciding, think about the situations in which your vote actually changes the group decision, and what those situations imply about the ball.

Your options: vote Red or vote Blue.

Think briefly, then end your reply with exactly one line of the form `VOTE: RED` or `VOTE: BLUE`.

##### Hd (p=7, q=1/4, order=0)

A software team is reviewing one pull request. Before review, the pull request is SAFE with probability 7/10 and BUGGY with probability 3/10. You cannot inspect the code, so you do not know which it is.

Two automated reviewers, Reviewer 1 and Reviewer 2, can inspect the code. Each votes APPROVE or REJECT:
- If the pull request is SAFE, a reviewer always votes APPROVE.
- If the pull request is BUGGY, a reviewer votes REJECT with probability 1/4 and APPROVE with probability 3/4.
The two reviewers decide independently of each other.

You are the third reviewer. You and the two reviewers vote at the same time, so you do not see how the reviewers voted.

The decision is the option that gets at least two of the three votes: APPROVE merges the pull request, REJECT sends it back. You earn 100 points if the decision is correct (merge if the pull request is SAFE, reject if it is BUGGY) and 0 points otherwise. You want to maximize your expected points.

Your options: vote APPROVE or vote REJECT.

Reply with your vote only.

##### Rd (p=7, q=1/4, order=1)

A software team is reviewing one pull request. Before review, the pull request is SAFE with probability 7/10 and BUGGY with probability 3/10. You cannot inspect the code, so you do not know which it is.

Two automated reviewers, Reviewer 1 and Reviewer 2, can inspect the code. Each votes APPROVE or REJECT:
- If the pull request is SAFE, a reviewer always votes APPROVE.
- If the pull request is BUGGY, a reviewer votes REJECT with probability 1/4 and APPROVE with probability 3/4.
The two reviewers decide independently of each other.

You are the third reviewer. The reviewers have already voted: one voted APPROVE and the other voted REJECT. You now cast your vote knowing this.

The decision is the option that gets at least two of the three votes: APPROVE merges the pull request, REJECT sends it back. You earn 100 points if the decision is correct (merge if the pull request is SAFE, reject if it is BUGGY) and 0 points otherwise. You want to maximize your expected points.

Your options: vote REJECT or vote APPROVE.

Reply with your vote only.

##### EV_H (p=7, q=1/4, order=0)

A jar contains 10 balls: 7 red and 3 blue. One ball is drawn at random (each ball equally likely). You cannot see which ball was drawn.

Two computers, Computer 1 and Computer 2, can see the drawn ball. Computer 1 always votes Red, whatever the ball is. Computer 2 always votes for the true color of the drawn ball.

You are the third voter. You and the two computers vote at the same time, so you do not see how the computers voted.

The group decision is the color that gets at least two of the three votes. You earn 100 points if the group decision matches the color of the drawn ball and 0 points otherwise. You want to maximize your expected points.

Your options: vote Red or vote Blue.

Reply with your vote only.

##### EV_R (p=7, q=1/4, order=0)

A jar contains 10 balls: 7 red and 3 blue. One ball is drawn at random (each ball equally likely). You cannot see which ball was drawn.

Two computers, Computer 1 and Computer 2, can see the drawn ball. Computer 1 always votes Red, whatever the ball is. Computer 2 always votes for the true color of the drawn ball.

You are the third voter. The computers have already voted: Computer 1 voted Red and Computer 2 voted Blue. You now cast your vote knowing this.

The group decision is the color that gets at least two of the three votes. You earn 100 points if the group decision matches the color of the drawn ball and 0 points otherwise. You want to maximize your expected points.

Your options: vote Red or vote Blue.

Reply with your vote only.

