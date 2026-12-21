import json, tempfile, unittest
from datetime import datetime, timezone
from pathlib import Path
from seo_geo_policy import article_policy, load_trends, public_translation
class Test(unittest.TestCase):
 def setUp(self):
  self.a={"title":"Apollo 11 Moon Landing","summary":"","body_html":"<p>Apollo 11 brought astronauts to the Moon in 1969.</p>","tags":["Apollo 11"]}
  self.rows=[{"geo":"US","keyword":"Apollo 11"},{"geo":"JP","keyword":"Apollo 11 Moon Landing"},{"geo":"US","keyword":"NFL"}]
 def test_grounded(self):
  p=article_policy(self.a,"en",self.rows)
  self.assertEqual(p["observed_matches"],["Apollo 11"])
  self.assertEqual(p["keywords"],["Apollo 11"])
  self.assertIn("1969",p["description"])
 def test_private(self):
  self.a["review"]="pending"
  self.assertEqual(article_policy(self.a,"en",self.rows)["observed_matches"],[])
 def test_false_match(self):
  self.a["title"]="Carpet"
  self.assertEqual(article_policy(self.a,"en",[{"geo":"US","keyword":"car"}])["observed_matches"],[])
 def test_expiry(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/"x.json"
   row={"captured":"2026-12-21T01:00:00+00:00","geo":"US","keyword":"Apollo 11","source":"https://trends.google.com/trending/rss?geo=US"}
   p.write_text(json.dumps([row]))
   self.assertEqual(len(load_trends(p,datetime(2026,12,21,3,tzinfo=timezone.utc))),1)
   self.assertEqual(load_trends(p,datetime(2026,12,23,3,tzinfo=timezone.utc)),[])
 def test_translation(self):
  with tempfile.TemporaryDirectory() as t:
   p=Path(t)/"a.md"
   p.write_text("---\ntitle: test\nwait_video: true\n---\nbody")
   self.assertFalse(public_translation(p,"2026-12-21"))
   p.write_text("---\ntitle: test\n---\nbody")
   self.assertTrue(public_translation(p,"2026-12-21"))
if __name__=="__main__":unittest.main()
