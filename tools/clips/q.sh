while [ $# -gt 0 ]; do python3 film.py $1 && bash fin.sh $1 $2; shift 2; done
