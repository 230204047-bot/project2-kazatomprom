# Kazatomprom: acid supply constraint

Auyezbek Eldar | 07N | 230204047

## Problem
Kazatomprom reduced its initial 2025 production guidance from 30,500-31,500 to 25,000-26,500 tonnes of uranium amid acid supply uncertainty and construction delays [1]. Acid prices rose from KZT 49,153/t in 2024 to 70,092/t in 2025 [3].

## Bottleneck
Acid availability at the mine input stage: procurement > delivery > input availability (constraint) > extraction > sale. This is a candidate constraint, not a measured site-level finding.

## H1
A: coverage below 90% is associated with greater modeled shortfall. B: imported supply has a higher modeled late-delivery share.

## H0
A: mean shortfall is equal across coverage groups. B: late-delivery status is independent of source.

## Result
Synthetic data, n=1,460: mean shortfall 17.42% vs 3.25%; Welch p=5.29e-261. Import late share 25.26% vs domestic 13.07%; chi-square p=2.05e-8. Both H0 rejected at 0.05 within the simulation only. Effects are built into the model, not evidence of actual mine performance.

## Advice
Validate with actual daily procurement and production logs; prioritize reliable supply and coordinate schedules with available inputs. Pilot supplier scheduling, measure late-delivery rates, and reassess the constraint before capital investment.

## Alternative reasons
Supplier capacity, transport reliability, internal allocation, and demand forecasting. Capacity is the first candidate based on public disclosures. Construction delays are a competing production constraint.

## Theory of Constraints
Identify with real logs; exploit existing supply through scheduling; subordinate production plans to available inputs; elevate through validated supplier capacity; repeat after monitoring.

## Sources (accessed 2026-12-13)
1. https://www.kazatomprom.kz/en/media/view/finansovie_rezultati_ao_nak_kazatomprom_za_1e_polugodie_2024_goda_i_obnovlenie_proizvodstvennih_planov_na_2025_god
2. https://www.kazatomprom.kz/storage/2a/kap_investor_handout_22082025_v4.pdf
3. https://www.kazatomprom.kz/storage/cc/integrated_annual_report_2025.pdf

## Reproduce
Run `python analysis.py` with pandas, numpy and scipy installed. All operational data are synthetic; see data_note.pdf.
