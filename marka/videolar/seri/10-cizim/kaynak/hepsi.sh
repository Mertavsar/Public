r(){ export YERINDE=1; STEP=$1 xvfb-run -a -s "-screen 0 1600x1600x24" v38/bin/python kare.py $2 $3 $4 $5 $6 >/dev/null 2>&1; echo $5 $(ls $5/*.png|wc -l); }
(r 4 o_sarimsak jumping fair1_ppf k_zipla; r 4 o_sarimsak wave_hello fair1_ppf k_el) &
(r 1 o_sarimsak zombie fair1_ppf k_yuru 0-300) &
(r 1 o_sarimsak dab fair1_ppf k_dans ; r 1 o_domuz2 jumping_jacks cmu1_pfp k_domuz) &
(r 3 o_sarimsak jesse_dance mixamo_fff k_dans2 0-700; r 1 o_sarimsak jumping_jacks cmu1_pfp k_jj) & wait; echo BITTI
