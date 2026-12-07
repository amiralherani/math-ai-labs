# Results

| ID | Section | Check | Book | Computed | Status |
|---|---|---|---|---|---|
| P2-14.18 | 14.18 | Entropy, cross-entropy and KL in bits | 1.15678, 1.18957, 0.032793 | 1.15678, 1.18957, 0.0327928 | OK |
| P2-14.18b | 14.18 | Identity H(P,Q) = H(P) + KL(P||Q) | 0 | 3.46945e-17 | OK |
| P3-20.31 | 20.31 | Transient growth of a Jordan block: ||J^40||_2 with rho=1 | 40.025 | 40.025 | OK |
| P3-23.2 | 23.2 | Distance to the origin goes from sqrt(53) to 7 | 7.28011, 7 | 7.28011, 7 | OK |
| P4-36.27 | 36.27 | Softmax weights for four scores | 0.246, 0.05, 0.605, 0.1 | 0.245817, 0.0496296, 0.604612, 0.0999417 | OK |
| P4-36.28a | 36.28 | Context with unrounded weights | 0.535 | 0.534936 | OK |
| P4-36.28b | 36.28 | Masking the third key | 0.622, 0.126, 0.253, 2.882 | 0.62171, 0.125521, 0.252769, 2.8821 | OK |
| P4-39.31 | 39.31 | MHA parameters at D=512 with four biases | 1050624 | 1050624 | OK |
| P4-47.27 | 47.27 | FFN weights in three blocks without bias: GELU 4x and SwiGLU | 13824, 13824 | 13824, 13824 | OK |
| P4-33.45 | 33.45 | Mean and descriptive spread of three seeds (divide by 3) | 97.83, 1.96 | 97.8333, 1.96143 | OK |
| P4-41.48 | 41.48 | Guessing level over six digits and a known EOS | 0.2286 | 0.228571 | OK |
| P5-51.9 | 51.9 | Path probabilities A,EOS and B,EOS | 0.18, 0.36 | 0.18, 0.36 | OK |
| P5-51.50-6 | 51.50 | Top-k with k=2 | 0.625, 0.375 | 0.625, 0.375 | OK |
| P5-51.50-7 | 51.50 | Top-p with p=0.9 | 0.526, 0.316, 0.158 | 0.526316, 0.315789, 0.157895 | OK |
| P5-52.13 | 52.13 | KV store from three to four positions | 48, 64 | 48, 64 | OK |
| P5-52.15 | 52.15 | KV memory at 32K: MHA, GQA-8, MQA | 16, 4, 0.5 | 16, 4, 0.5 | OK |
| P5-55.17 | 55.17 | Bradley-Terry preference at a gap of 1.5 | 0.818 | 0.817574 | OK |
| P5-54.45 | 54.45 | TD error at a true end and at truncation | 0.6, 1.32 | 0.6, 1.32 | OK |
| P5-53.50 | 53.50 | Semantic entropy for groups 4,1,1 | 0.8676 | 0.867563 | OK |
| P5-50.10 | 50.10 | Loss floor for balanced ambiguity and perplexity | 0.693, 2 | 0.693147, 2 | OK |
| P5-60.48 | 60.48 | Wilson upper bounds for 21/1000 and 0/1000 | 0.032, 0.0038 | 0.0318905, 0.0038269 | OK |
| P5-61.32 | 61.32 | Error budget for 99.9% availability over 30 days | 43.2 | 43.2 | OK |

22 of 22 checks passed.
