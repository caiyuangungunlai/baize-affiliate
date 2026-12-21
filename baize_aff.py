#!/usr/bin/env python3
"""BAIZE Affiliate System - zero config. Score programs, plan content, estimate (hypothetical)."""
import argparse, json
PROGRAMS=[
 {"name":"PartnerStack SaaS/AI","cat":"SaaS/AI","recurring":True,"payout":"PayPal/Stripe","min":5,"cookie":90,"cn":3},
 {"name":"Impact SaaS","cat":"SaaS","recurring":False,"payout":"PayPal/bank","min":10,"cookie":30,"cn":3},
 {"name":"Awin","cat":"综合","recurring":False,"payout":"Payoneer","min":20,"cookie":30,"cn":5},
 {"name":"CJ Affiliate","cat":"综合","recurring":False,"payout":"Payoneer/bank","min":50,"cookie":45,"cn":4},
 {"name":"Admitad","cat":"综合","recurring":False,"payout":"Payoneer/USDT","min":20,"cookie":30,"cn":5},
 {"name":"ElevenLabs","cat":"AI","recurring":True,"payout":"PartnerStack","min":5,"cookie":90,"cn":3},
 {"name":"Make","cat":"自动化","recurring":True,"payout":"PartnerStack","min":5,"cookie":90,"cn":3},
 {"name":"Semrush","cat":"SEO","recurring":False,"payout":"Impact","min":10,"cookie":120,"cn":3},
]
def score(p):
 s=p["cn"]*10+(20 if p["recurring"] else 0)+min(p["cookie"],120)/6-max(p["min"],0)/5
 return round(s,1)
def main():
 a=argparse.ArgumentParser(); a.add_argument("cmd",choices=["demo","list","estimate","plan"])
 a.add_argument("--clicks",type=int,default=1000); a.add_argument("--conv",type=float,default=0.02); a.add_argument("--commission",type=float,default=30)
 x=a.parse_args()
 if x.cmd in("demo","list"):
  for p in sorted(PROGRAMS,key=score,reverse=True): print(score(p),p["name"],p["cat"],"持续分成" if p["recurring"] else "一次性",p["payout"])
 elif x.cmd=="estimate":
  orders=x.clicks*x.conv; print(json.dumps({"假设点击":x.clicks,"假设转化率":x.conv,"假设订单":orders,"假设佣金USD":orders*x.commission,"说明":"假设测算非收入承诺"},ensure_ascii=False))
 else:
  print("30天:选1赛道->注册2联盟->做对比/教程内容->披露联盟链接->监测点击转化->只放大已出单品类")
if __name__=="__main__": main()
