.PHONY: test eval demo sample-demo web status

test:
	python3 evals/run_baseline.py
	python3 evals/run_model_eval.py
	python3 evals/compare_evals.py

eval: test

demo:
	python3 app/demo_cli.py

sample-demo:
	@printf '%s\n' "Mom has 3 days left of Lisinopril. Walgreens says refill is pending doctor approval. Cardiology follow-up is next Tuesday at 10am. She felt dizzy after lunch yesterday. Sister thinks appointment is Wednesday but calendar says Tuesday." | python3 app/demo_cli.py

web:
	python3 app/web_demo.py

status:
	git status
