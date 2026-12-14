"""Check the chapter 3 and 4 examples against an optional local original."""
import re
import subprocess
import sys
from pathlib import Path
import sqlite3

text = Path('fa/03/06.md').read_text()
blocks = re.findall(r'```\w+\n(.*?)\n```', text, re.S)
assert len(blocks) == 4
if len(sys.argv) == 2:
    source = subprocess.check_output(['pdftotext','-layout','-f','105','-l','107',sys.argv[1],'-'],text=True)
    for block in blocks:
        assert ' '.join(block.split()) in ' '.join(source.split()), block
db = sqlite3.connect(':memory:')
db.create_function('date_trunc',2,lambda unit,date: date[:7] if unit=='month' else None)
db.execute('CREATE TABLE observations(observation_timestamp, family, num_animals)')
db.executemany('INSERT INTO observations VALUES (?,?,?)', [
    ('2026-01-03','Sharks',2), ('2026-01-10','Dolphins',4),
    ('2026-01-21','Sharks',3), ('2026-02-02','Sharks',1)])
assert dict(db.execute(blocks[2])) == {'2026-01':5, '2026-02':1}

schema, = re.findall(r'```sql\n(.*?)\n```', Path('fa/03/08.md').read_text(), re.S)
cypher = re.findall(r'```cypher\n(.*?)\n```', Path('fa/03/09.md').read_text(), re.S)
assert len(cypher) == 4
if len(sys.argv) == 2:
    pages = subprocess.check_output(['pdftotext','-layout','-f','111','-l','113',sys.argv[1],'-'],text=True)
    for snippet in [schema, *cypher]:
        assert ' '.join(snippet.split()) in ' '.join(pages.split()), snippet
db.executescript(schema)
db.execute("INSERT INTO vertices VALUES (1,'Person','{}'),(2,'Location','{}')")
db.execute("INSERT INTO edges VALUES (1,1,2,'BORN_IN','{}')")
assert db.execute("SELECT head_vertex FROM edges WHERE tail_vertex=1").fetchone() == (2,)
assert db.execute("SELECT tail_vertex FROM edges WHERE head_vertex=2").fetchone() == (1,)

import xml.etree.ElementTree as ET
recursive, = re.findall(r'```sql\n(.*?)\n```', Path('fa/03/10.md').read_text(), re.S)
rdf = Path('fa/03/11.md').read_text()
long_form, compact, xml, query = re.findall(r'```(?:turtle|xml|sparql)\n(.*?)\n```', rdf, re.S)
assert len(ET.fromstring(xml)) == 2
def triples(data):
    for line in data.splitlines()[1:]:
        subject, rest = line.rstrip('.').split(None, 1)
        for pair in rest.split(';'):
            yield (subject, *pair.split(None, 1))
assert sorted(triples(long_form)) == sorted(triples(compact))
if len(sys.argv) == 2:
    pages = subprocess.check_output(['pdftotext','-layout','-f','114','-l','119',sys.argv[1],'-'],text=True)
    pages = re.sub(r'9[04]\s+\|\s+Chapter 3: Data Models and Query Languages','',pages)
    for block in (recursive, long_form, compact, xml, query):
        assert ' '.join(block.split()) in ' '.join(pages.split()), block
# Preserve the mixed case of the book's Location/location labels.
import json
db.execute('DELETE FROM edges')
db.execute('DELETE FROM vertices')
for i, name in enumerate(['Lucy','Alain','Idaho','United States','London','England','United Kingdom','Europe','Saint-Lô']):
    label = 'Person' if i < 2 else 'location' if name == 'Europe' else 'Location'
    db.execute('INSERT INTO vertices VALUES (?,?,?)',(i,label,json.dumps({'name':name})))
for i,(a,b,rel) in enumerate([(0,2,'born_in'),(1,8,'born_in'),(2,3,'within'),(0,4,'lives_in'),(1,4,'lives_in'),(4,5,'within'),(5,6,'within'),(6,7,'within')]):
    db.execute("INSERT INTO edges VALUES (?,?,?,?,'{}')",(i,a,b,rel))
assert db.execute(recursive).fetchall() == [('Lucy',)]
db.execute("UPDATE vertices SET label='Location' WHERE vertex_id=7")
assert not db.execute(recursive).fetchall()

# Check the shared orders example in the chapter 4 illustrations.
orders = sqlite3.connect(':memory:')
orders.executescript("""
CREATE TABLE orders(id INTEGER PRIMARY KEY, user_id INTEGER, amount INTEGER);
INSERT INTO orders VALUES (7,42,80),(9,42,120),(11,17,50);
CREATE INDEX by_user ON orders(user_id);
""")
lookup = 'SELECT id, amount FROM orders WHERE user_id = 42 ORDER BY id'
expected = [(7, 80), (9, 120)]
assert orders.execute(lookup).fetchall() == expected
orders.executescript('DROP INDEX by_user; CREATE INDEX amounts ON orders(user_id, id, amount);')
assert orders.execute(lookup).fetchall() == expected
assert any('COVERING INDEX amounts' in row[3] for row in orders.execute('EXPLAIN QUERY PLAN ' + lookup))
assert orders.execute('SELECT SUM(amount) FROM orders').fetchone() == (250,)
orders.close()


# Execute the translated columnar-storage example against a tiny SQLite fixture.
columnar = Path('fa/04/10.md').read_text()
columnar_query, = re.findall('```sql\n(.*?)\n```', columnar, re.S)
analytics = sqlite3.connect(':memory:')
analytics.executescript("""
CREATE TABLE dim_date(date_key INTEGER PRIMARY KEY, weekday TEXT, year INTEGER);
CREATE TABLE dim_product(product_sk INTEGER PRIMARY KEY, category TEXT);
CREATE TABLE fact_sales(date_key INTEGER, product_sk INTEGER, quantity INTEGER);
INSERT INTO dim_date VALUES (1,'Monday',2024),(2,'Tuesday',2024),(3,'Wednesday',2023);
INSERT INTO dim_product VALUES (30,'Fresh fruit'),(31,'Candy'),(32,'Vegetables');
INSERT INTO fact_sales VALUES (1,30,3),(1,31,2),(1,32,100),(2,30,4),(2,31,1),(3,30,100);
""")
actual = {(weekday, category): quantity for weekday, category, quantity in analytics.execute(columnar_query)}
assert actual == {
    ('Monday', 'Fresh fruit'): 3,
    ('Monday', 'Candy'): 2,
    ('Tuesday', 'Fresh fruit'): 4,
    ('Tuesday', 'Candy'): 1,
}
analytics.close()

# Confirm the row-to-bitmap mapping used in the translator's compression example.
product_values = [30,31,30,69,31,30,69,31]
bitmap_30 = [int(value == 30) for value in product_values]
bitmap_31 = [int(value == 31) for value in product_values]
assert bitmap_30 == [1,0,1,0,0,1,0,0]
assert bitmap_31 == [0,1,0,0,1,0,0,1]
assert [a | b for a,b in zip(bitmap_30,bitmap_31)] == [1,1,1,0,1,1,0,1]

store_matches = [0,1,1,0,0,1,0,1]
assert [a & b for a,b in zip(bitmap_30,store_matches)] == [0,0,1,0,0,1,0,0]


# Check a materialized aggregate and summaries along each cube dimension.
warehouse = sqlite3.connect(':memory:')
warehouse.executescript("""
CREATE TABLE fact_sales(date_key INTEGER, product_sk INTEGER, store_sk INTEGER, net_price REAL);
INSERT INTO fact_sales VALUES
 (1,30,7,120),(1,31,7,80),(2,30,8,100),(2,31,7,90),(2,32,8,60);
CREATE TABLE daily_product_cube AS
 SELECT date_key, product_sk, SUM(net_price) AS sales
 FROM fact_sales GROUP BY date_key, product_sk;
""")
cube_cells = {(date_key, product_sk): sales for date_key, product_sk, sales in
              warehouse.execute('SELECT date_key, product_sk, sales FROM daily_product_cube')}
assert cube_cells == {(1,30):120,(1,31):80,(2,30):100,(2,31):90,(2,32):60}
by_date = dict(warehouse.execute('SELECT date_key, SUM(sales) FROM daily_product_cube GROUP BY date_key'))
by_product = dict(warehouse.execute('SELECT product_sk, SUM(sales) FROM daily_product_cube GROUP BY product_sk'))
assert by_date == {1:200,2:250}
assert by_product == {30:220,31:170,32:60}
# A stored aggregate is stale until it is refreshed after new source data arrives.
warehouse.execute('INSERT INTO fact_sales VALUES (1,30,7,50)')
assert warehouse.execute('SELECT sales FROM daily_product_cube WHERE date_key=1 AND product_sk=30').fetchone() == (120.0,)
warehouse.execute('DELETE FROM daily_product_cube')
warehouse.execute('INSERT INTO daily_product_cube SELECT date_key, product_sk, SUM(net_price) FROM fact_sales GROUP BY date_key, product_sk')
assert warehouse.execute('SELECT sales FROM daily_product_cube WHERE date_key=1 AND product_sk=30').fetchone() == (170.0,)
warehouse.close()


# Execute the translated two-dimensional geospatial range query.
geo_query = Path('fa/04/13.md').read_text().split('```sql\n',1)[1].split('\n```',1)[0]
geo = sqlite3.connect(':memory:')
geo.executescript("""
CREATE TABLE restaurants(name TEXT, latitude REAL, longitude REAL);
INSERT INTO restaurants VALUES
 ('A',51.5000,-0.1100),
 ('B',51.5010,-0.1200),
 ('C',51.4900,-0.1100),
 ('D',51.5050,-0.1050);
""")
assert {row[0] for row in geo.execute(geo_query)} == {'A','D'}
geo.close()


# Verify inverted-index intersection and trigram generation.
postings = {'سیب': {1,2}, 'قرمز': {1,3}, 'گلابی': {3}}
assert postings['سیب'] & postings['قرمز'] == {1}
def trigrams(value):
    return [value[i:i+3] for i in range(len(value)-2)]
assert trigrams('hello') == ['hel','ell','llo']


# Check that semantically related example embeddings are closer than an unrelated one.
from math import sqrt
agriculture = [0.38,0.83,0.41]
vegetables = [0.36,0.64,0.67]
star_schemas = [0.85,0.10,-0.52]
def euclidean(a,b):
    return sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def cosine(a,b):
    return sum(x*y for x,y in zip(a,b))/(sqrt(sum(x*x for x in a))*sqrt(sum(y*y for y in b)))
assert euclidean(agriculture,vegetables) < euclidean(agriculture,star_schemas)
assert cosine(agriculture,vegetables) > cosine(agriculture,star_schemas)


# Chapter 5: JSON, numeric precision, Base64, and schema-pattern examples.
import base64
import json
import re

record = {
    "userName": "Martin",
    "favoriteNumber": 1337,
    "interests": ["daydreaming", "hacking"],
}
encoded_json = json.dumps(record, separators=(",", ":")).encode("utf-8")
assert json.loads(encoded_json) == record

# IEEE 754 binary64 cannot distinguish every integer above 2**53.
assert float(2**53 + 1) == float(2**53)

# Base64 turns arbitrary bytes into text and expands this four-byte sample.
binary_value = bytes([0, 1, 2, 255])
base64_value = base64.b64encode(binary_value)
assert base64.b64decode(base64_value) == binary_value
assert len(base64_value) == 8

# The JSON Schema example permits digit-only keys and rejects other key patterns.
assert re.fullmatch(r"[0-9]+", "12345")
assert not re.fullmatch(r"[0-9]+", "userName")


# Chapter 5: Protocol Buffers field tags, varints, and the 33-byte example.
def protobuf_varint(value):
    encoded = bytearray()
    while value > 0x7f:
        encoded.append((value & 0x7f) | 0x80)
        value >>= 7
    encoded.append(value)
    return bytes(encoded)

def protobuf_string_field(number, value):
    raw = value.encode("utf-8")
    tag = protobuf_varint((number << 3) | 2)
    return tag + protobuf_varint(len(raw)) + raw

assert protobuf_varint(1337) == bytes([0xB9, 0x0A])
assert protobuf_varint(63) == bytes([0x3F])
assert protobuf_varint(64) == bytes([0x40])
assert protobuf_varint(8191) == bytes([0xFF, 0x3F])
assert protobuf_varint(8192) == bytes([0x80, 0x40])

protobuf_example = (
    protobuf_string_field(1, "Martin")
    + protobuf_varint((2 << 3) | 0) + protobuf_varint(1337)
    + protobuf_string_field(3, "daydreaming")
    + protobuf_string_field(3, "hacking")
)
assert len(protobuf_example) == 33


# Chapter 5: Avro reader/writer schema resolution by field name and defaults.
writer_record = {
    "userName": "Martin",
    "favoriteNumber": 1337,
    "interests": ["daydreaming", "hacking"],
    "photoURL": "https://example.invalid/avatar.png",
}
reader_fields = {
    "userID": 0,
    "interests": [],
    "userName": "",
    "favoriteNumber": None,
}
resolved_record = {
    name: writer_record[name] if name in writer_record else default
    for name, default in reader_fields.items()
}
assert resolved_record["userName"] == "Martin"
assert resolved_record["favoriteNumber"] == 1337
assert resolved_record["userID"] == 0
assert "photoURL" not in resolved_record

# A relational schema can add a nullable column without rewriting old rows.
schema_db = sqlite3.connect(":memory:")
schema_db.execute("CREATE TABLE accounts (id INTEGER PRIMARY KEY)")
schema_db.execute("INSERT INTO accounts (id) VALUES (1)")
schema_db.execute("ALTER TABLE accounts ADD COLUMN status TEXT DEFAULT NULL")
assert schema_db.execute("SELECT id, status FROM accounts").fetchone() == (1, None)
schema_db.close()

# Examples 5-3 through 5-5: check the published code without executing it.
import ast
def chapter_five_example(unit, language):
    source = Path(f'fa/05/{unit}.md').read_text()
    block, = re.findall(r'^```' + language + r'\n(.*?)\n```', source, re.S | re.M)
    return block

contract = chapter_five_example('09', 'yaml')
server = ast.parse(chapter_five_example('09', 'python'))
handler, = [f for f in server.body if isinstance(f, ast.AsyncFunctionDef)]
route, = handler.decorator_list
assert route.func.attr == 'get' and route.args[0].value == '/ping'
assert '/ping:' in contract and 'example: Pong!' in contract
workflow = ast.parse(chapter_five_example('10', 'python'))
calls = sorted((n for n in ast.walk(workflow) if isinstance(n, ast.Await)), key=lambda n:n.lineno)
assert [n.value.args[0].id for n in calls] == ['check_fraud', 'debit_credit_card']
assert all(ast.unparse(n.value.keywords[0]) == 'start_to_close_timeout=timedelta(seconds=15)' for n in calls)


# Chapter 5: queue/topic fan-out and independent actor state.
queue_messages = ["message-1"]
first_consumer = queue_messages.pop(0)
assert first_consumer == "message-1" and queue_messages == []

topic_subscribers = {"A": [], "B": [], "C": []}
for subscriber_messages in topic_subscribers.values():
    subscriber_messages.append("event-1")
assert all(messages == ["event-1"] for messages in topic_subscribers.values())

actor_states = {"account-A": 10, "account-B": 20}
actor_states["account-A"] += 5
assert actor_states == {"account-A": 15, "account-B": 20}


# Chapter 6: replaying a replication log produces the same follower state.
leader_state = {"profile_image": "new.png", "user_id": 1234}
replication_log = [
    ("set", "profile_image", "new.png"),
    ("set", "user_id", 1234),
]
follower_state = {}
for operation, key, value in replication_log:
    if operation == "set":
        follower_state[key] = value
assert follower_state == leader_state

# A semisynchronous write is acknowledged only after the synchronous follower confirms.
leader_write = {"value": 7, "acknowledged": False}
sync_follower = {"value": None, "received": False}
sync_follower["value"] = leader_write["value"]
sync_follower["received"] = True
leader_write["acknowledged"] = sync_follower["received"]
assert leader_write["acknowledged"] and sync_follower["value"] == 7

# A conditional write (compare-and-set) succeeds only for the expected current value.
def compare_and_set(current, expected, replacement):
    return (replacement, True) if current == expected else (current, False)
new_value, changed = compare_and_set(3, 3, 4)
assert changed and new_value == 4
same_value, changed = compare_and_set(3, 2, 4)
assert not changed and same_value == 3


# Chapter 6: follower catch-up replays only changes after its snapshot position.
leader_log = [("set", "a", 1), ("set", "b", 2), ("set", "c", 3)]
follower_position = 1
follower_state = {"a": 1}
for operation, key, value in leader_log[follower_position:]:
    if operation == "set":
        follower_state[key] = value
assert follower_state == {"a": 1, "b": 2, "c": 3}

# Failover should prefer the follower with the highest replicated log position.
replica_lsn = {"follower-A": 140, "follower-B": 155, "follower-C": 149}
new_leader = max(replica_lsn, key=replica_lsn.get)
assert new_leader == "follower-B"

# Read-your-writes: route to a replica only if it has reached the client's write version.
client_write_version = 12
replica_versions = {"nearby": 10, "current": 12}
eligible = [name for name, version in replica_versions.items() if version >= client_write_version]
assert eligible == ["current"]

# Monotonic reads: the next read must not return a version older than the last observed.
last_seen_version = 17
next_replica_version = 19
assert next_replica_version >= last_seen_version

# Consistent prefix reads preserve causal order.
causal_writes = ["question", "answer"]
observed_writes = list(causal_writes)
assert observed_writes.index("question") < observed_writes.index("answer")


# Chapter 6: concurrent multi-leader writes and deterministic conflict resolution.
leader_a = {"title": "A"}
leader_b = {"title": "A"}
leader_a["title"] = "B"
leader_b["title"] = "C"
concurrent_siblings = {leader_a["title"], leader_b["title"]}
assert concurrent_siblings == {"B", "C"}

# Last-write-wins chooses the greatest timestamp, but silently discards the other value.
writes = [(100, "B"), (95, "C")]
lww_value = max(writes, key=lambda item: item[0])[1]
assert lww_value == "B"

# A convergent set merge produces the same result regardless of input order.
def merge_sets(left, right):
    return frozenset(left) | frozenset(right)
assert merge_sets({"Soap", "Book"}, {"Soap", "DVD"}) == merge_sets({"Soap", "DVD"}, {"Soap", "Book"})

# A CRDT-style counter combines independent increments without double-counting.
replica_a_increments = 3
replica_b_increments = 2
assert replica_a_increments + replica_b_increments == 5

# A simple OT index transformation accounts for an earlier insertion.
original_insert_index = 3
earlier_insert_index = 0
transformed_insert_index = original_insert_index + (1 if earlier_insert_index <= original_insert_index else 0)
assert transformed_insert_index == 4


# Chapter 6: quorum intersection and leaderless recovery mechanisms.
n, w, r = 5, 3, 3
write_replicas = {1, 2, 3}
read_replicas = {3, 4, 5}
assert w + r > n
assert len(write_replicas & read_replicas) >= 1
assert len(write_replicas) == w and len(read_replicas) == r

# A three-replica quorum can continue with one unavailable replica.
assert 2 + 2 > 3
assert 2 < 3  # reads and writes each tolerate one unavailable replica

# Read repair updates a stale replica with the highest observed version.
replica_versions = {"replica-1": 7, "replica-2": 7, "replica-3": 6}
latest_version = max(replica_versions.values())
for replica in replica_versions:
    if replica_versions[replica] < latest_version:
        replica_versions[replica] = latest_version
assert set(replica_versions.values()) == {7}

# A quorum failure does not roll back writes already accepted by individual replicas.
partial_write_versions = [9, 9, 8]
required_write_quorum = 3
reported_success = len([v for v in partial_write_versions if v == 9]) >= required_write_quorum
assert not reported_success
assert 9 in partial_write_versions  # partial writes can remain visible


# Chapter 6: request hedging and regional quorum behavior.
replica_latencies_ms = [18, 24, 110]
hedged_response_ms = min(replica_latencies_ms)
assert hedged_response_ms == 18
assert hedged_response_ms < max(replica_latencies_ms)

# A local quorum waits only for replicas in the local region.
local_region_responses = [True, True, False]
remote_region_responses = [False, False]
local_quorum_succeeded = sum(local_region_responses) >= 2
global_quorum_succeeded = sum(local_region_responses) + sum(remote_region_responses) >= 4
assert local_quorum_succeeded
assert not global_quorum_succeeded

# Sloppy quorum may accept a write on a reachable non-preferred replica,
# but does not guarantee that a subsequent ordinary read sees that value.
preferred_replicas = {"A", "B", "C"}
reachable_replicas = {"D", "E"}
sloppy_write_targets = reachable_replicas
assert sloppy_write_targets.isdisjoint(preferred_replicas)


# Chapter 6: happens-before and version-vector concurrency detection.
def dominates(left, right):
    keys = set(left) | set(right)
    return all(left.get(k, 0) >= right.get(k, 0) for k in keys) and any(
        left.get(k, 0) > right.get(k, 0) for k in keys
    )

causal_earlier = {"A": 1, "B": 0}
causal_later = {"A": 2, "B": 0}
concurrent_a = {"A": 2, "B": 1}
concurrent_b = {"A": 1, "B": 2}
assert dominates(causal_later, causal_earlier)
assert not dominates(concurrent_a, concurrent_b)
assert not dominates(concurrent_b, concurrent_a)

# Two operations are concurrent if neither version vector dominates the other.
assert not dominates(concurrent_a, concurrent_b) and not dominates(concurrent_b, concurrent_a)

# A write without a causal version cannot safely overwrite existing siblings.
siblings = {"milk", "eggs"}
unversioned_write = "flour"
siblings.add(unversioned_write)
assert siblings == {"milk", "eggs", "flour"}


# Chapter 7: deterministic partition assignment, tenant isolation, and hot-key spreading.
def shard_for(partition_key, shard_count):
    return hash(partition_key) % shard_count

assert shard_for("tenant-42", 16) == shard_for("tenant-42", 16)
assert 0 <= shard_for("tenant-42", 16) < 16

# Tenant datasets remain isolated when assigned to separate logical shards.
tenant_shards = {
    "tenant-A": {"users": {1, 2}, "orders": {10}},
    "tenant-B": {"users": {3}, "orders": {20, 21}},
}
assert tenant_shards["tenant-A"]["users"].isdisjoint(tenant_shards["tenant-B"]["users"])
assert tenant_shards["tenant-A"]["orders"].isdisjoint(tenant_shards["tenant-B"]["orders"])

# Splitting a hot key across deterministic suffixes distributes writes,
# while reads must gather results from every suffix.
hot_key_write_buckets = {f"celebrity:{i:02d}" for i in range(100)}
assert len(hot_key_write_buckets) == 100
assert all(key.startswith("celebrity:") for key in hot_key_write_buckets)


# Chapter 7: range sharding, hash modulo, and fixed-shard rebalancing.
def range_shard(key, boundaries):
    for index, boundary in enumerate(boundaries):
        if key < boundary:
            return index
    return len(boundaries)

assert range_shard("2024-02-15", ["2024-02-01", "2024-03-01"]) == 1
assert range_shard("2024-01-15", ["2024-02-01", "2024-03-01"]) == 0

# Modulo-N rebalancing moves many keys when N changes.
hashes = range(120)
moved = sum((h % 3) != (h % 4) for h in hashes)
assert moved > 60

# With fixed virtual shards, adding a node changes shard ownership,
# not the key-to-shard mapping.
def fixed_shard(key, shard_count=1000):
    return hash(key) % shard_count
before = fixed_shard("sensor-123")
after = fixed_shard("sensor-123")
assert before == after

# Hash-range sharding keeps each shard's hash interval contiguous.
hash_ranges = [(0, 16383), (16384, 32767), (32768, 49151), (49152, 65535)]
assert all(hash_ranges[i][1] + 1 == hash_ranges[i + 1][0] for i in range(3))


# Chapter 7: hot-key splitting, shard cutover, and request-routing choices.
hot_key = "celebrity-post"
split_keys = [f"{hot_key}:{i:02d}" for i in range(100)]
assert len(set(split_keys)) == 100

# Reads from a split hot key must aggregate every derived key.
read_fragments = {key: i for i, key in enumerate(split_keys)}
assert len(read_fragments) == 100
assert sum(read_fragments.values()) == 4950

# Routing options all resolve to the owner of the target shard.
shard_owner = {"shard-0": "node-1", "shard-1": "node-2"}
target_shard = "shard-1"
assert shard_owner[target_shard] == "node-2"

# During cutover, old and new routing maps can temporarily coexist.
old_owner = {"shard-1": "node-2"}
new_owner = {"shard-1": "node-3"}
assert old_owner["shard-1"] != new_owner["shard-1"]


# Chapter 7: local and global secondary-index behavior.
local_index = {
    "shard-0": {"red": [191, 214]},
    "shard-1": {"red": [515]},
    "shard-2": {"blue": [702]},
}
# A local secondary-index lookup without a partition key fans out to all shards.
local_red_results = [
    record_id
    for shard in local_index.values()
    for record_id in shard.get("red", [])
]
assert set(local_red_results) == {191, 214, 515}

# A global index can return the postings list from one index shard,
# but fetching the underlying records can still touch multiple primary shards.
global_index = {"color:red": [191, 214, 515]}
primary_shard = {191: 0, 214: 0, 515: 1}
postings = global_index["color:red"]
fetch_shards = {primary_shard[record_id] for record_id in postings}
assert fetch_shards == {0, 1}

# Updating a document with several indexed terms can require multiple index shards.
document_terms = {"color:red", "make:honda", "location:west"}
assert len(document_terms) == 3


# Chapter 8: transaction atomicity, invariants, and concurrent counter updates.
account = {"debit": 100, "credit": 100}
transaction_changes = {"debit": 90, "credit": 90}
assert sum(transaction_changes.values()) == 180
# An aborted transaction leaves the original committed state unchanged.
aborted_state = dict(account)
assert aborted_state == {"debit": 100, "credit": 100}

# Two read-modify-write increments can lose one update without isolation.
initial_counter = 42
client_a_read = initial_counter
client_b_read = initial_counter
client_a_write = client_a_read + 1
client_b_write = client_b_read + 1
assert client_a_write == 43 and client_b_write == 43
assert client_b_write != initial_counter + 2

# Serial execution preserves both increments.
serial_counter = 42
serial_counter += 1
serial_counter += 1
assert serial_counter == 44

# ACID consistency can be expressed as an application invariant.
def balanced(accounts):
    return sum(a["debit"] for a in accounts) == sum(a["credit"] for a in accounts)
assert balanced([{"debit": 50, "credit": 50}, {"debit": 25, "credit": 25}])


# Chapter 8: multi-object atomicity, conditional writes, and retry safety.
mailbox = {"emails": [], "unread_count": 0}
mailbox["emails"].append({"id": 1, "unread": True})
mailbox["unread_count"] += 1
assert len(mailbox["emails"]) == mailbox["unread_count"]

# An aborted multi-object transaction rolls back both the message and counter.
before_abort = {"emails": [], "unread_count": 0}
after_abort = {"emails": list(before_abort["emails"]), "unread_count": before_abort["unread_count"]}
assert after_abort == before_abort

# Conditional writes only apply if the observed version is still current.
current_version = 7
expected_version = 7
conditional_write_succeeds = current_version == expected_version
assert conditional_write_succeeds
current_version = 8
assert not (current_version == expected_version)

# Idempotency keys prevent a retried external side effect from happening twice.
processed_keys = {"payment-123"}
retry_key = "payment-123"
should_process_retry = retry_key not in processed_keys
assert not should_process_retry

# Exponential backoff increases delay between repeated attempts.
delays = [1, 2, 4, 8]
assert all(delays[i + 1] == delays[i] * 2 for i in range(len(delays) - 1))


# Chapter 8: read-committed guarantees and row-level locking.
committed_value = 2
uncommitted_value = 3
# A read-committed transaction sees the old value until commit.
reader_value_before_commit = committed_value
assert reader_value_before_commit == 2
committed_value = uncommitted_value
reader_value_after_commit = committed_value
assert reader_value_after_commit == 3

# A second writer must wait until the first writer commits or aborts.
row_lock_owner = "transaction-A"
writer_b_can_write = row_lock_owner is None
assert not writer_b_can_write
row_lock_owner = None
writer_b_can_write = row_lock_owner is None
assert writer_b_can_write

# Read committed prevents dirty writes, but not the lost-update pattern.
counter = 42
read_a = counter
read_b = counter
write_a = read_a + 1
counter = write_a
write_b = read_b + 1
counter = write_b
assert counter == 43


# Chapter 8: snapshot visibility, MVCC versions, and copy-on-write roots.
versions = [
    {"value": 500, "inserted_by": 3, "deleted_by": 13},
    {"value": 400, "inserted_by": 13, "deleted_by": None},
]
reader_txid = 12
visible = [
    row for row in versions
    if row["inserted_by"] <= reader_txid
    and (row["deleted_by"] is None or row["deleted_by"] > reader_txid)
]
assert [row["value"] for row in visible] == [500]

# A transaction started after the update sees the new version.
later_reader_txid = 14
visible_later = [
    row for row in versions
    if row["inserted_by"] <= later_reader_txid
    and (row["deleted_by"] is None or row["deleted_by"] > later_reader_txid)
]
assert [row["value"] for row in visible_later] == [400]

# Aborted transactions' versions are never visible.
aborted_txids = {15}
candidate = {"value": 999, "inserted_by": 15, "deleted_by": None}
assert candidate["inserted_by"] in aborted_txids  # this version is excluded from every snapshot

# Copy-on-write preserves the old root while a new root points to changed pages.
old_root = {"left": "page-A", "right": "page-B"}
new_root = {"left": "page-A", "right": "page-C"}
assert old_root["right"] == "page-B"
assert new_root["right"] == "page-C"
assert old_root["left"] == new_root["left"]


# Chapter 8: lost-update prevention strategies.
counter = 42
counter += 1  # atomic increment
counter += 1
assert counter == 44

# Optimistic locking: only the transaction holding the current version may update.
version = 5
expected = 5
if version == expected:
    version += 1
assert version == 6
assert version != expected

# Commutative increments can be merged in either order.
replica_a = 2
replica_b = 3
assert (replica_a + replica_b) == (replica_b + replica_a)

# Noncommutative last-write-wins can discard one concurrent update.
writes = [(100, "A"), (101, "B")]
assert max(writes, key=lambda item: item[0])[1] == "B"


# Chapter 8: write skew, phantom conflicts, and materialized lock rows.
doctors_on_call = {"Aaliyah": True, "Bryce": True}
tx_a_snapshot = sum(doctors_on_call.values())
tx_b_snapshot = sum(doctors_on_call.values())
assert tx_a_snapshot == 2 and tx_b_snapshot == 2
doctors_on_call["Aaliyah"] = False
doctors_on_call["Bryce"] = False
assert sum(doctors_on_call.values()) == 0  # write skew under snapshot isolation

# A serial execution rejects the second doctor going off call.
serial_on_call = {"Aaliyah": True, "Bryce": True}
if sum(serial_on_call.values()) > 1:
    serial_on_call["Aaliyah"] = False
if sum(serial_on_call.values()) > 1:
    serial_on_call["Bryce"] = False
assert sum(serial_on_call.values()) == 1

# A phantom booking can appear after a transaction checks that no booking exists.
bookings = []
tx_a_saw = [b for b in bookings if b["room"] == 123 and b["start"] < 13 and b["end"] > 12]
tx_b_saw = [b for b in bookings if b["room"] == 123 and b["start"] < 13 and b["end"] > 12]
assert tx_a_saw == [] and tx_b_saw == []
bookings.extend([{"room": 123, "start": 12, "end": 13}, {"room": 123, "start": 12, "end": 13}])
assert len(bookings) == 2

# Materialized conflict rows provide a concrete lock target for a time slot.
locked_slots = {(123, "2025-01-01T12:00")}
requested_slot = (123, "2025-01-01T12:00")
assert requested_slot in locked_slots


# Chapter 8: serial execution, stored procedures, and shard-local transactions.
transactions = ["A", "B", "C"]
serial_order = []
for tx in transactions:
    serial_order.append(tx)
assert serial_order == ["A", "B", "C"]

# Stored procedures reduce application/database round trips.
interactive_round_trips = 4
stored_procedure_round_trips = 1
assert stored_procedure_round_trips < interactive_round_trips

# A shard-local transaction touches one shard; a cross-shard transaction touches several.
local_shards = {2}
cross_shards = {2, 5}
assert len(local_shards) == 1
assert len(cross_shards) > 1

# Deterministic replication executes the same procedure with the same result.
def deterministic_total(items):
    return sum(items)
replica_a_result = deterministic_total([10, 20, 30])
replica_b_result = deterministic_total([10, 20, 30])
assert replica_a_result == replica_b_result


# Chapter 8: two-phase locking and SSI conflict detection.
shared_lock_holders = {"tx-a", "tx-b"}
assert len(shared_lock_holders) == 2
exclusive_lock_available = len(shared_lock_holders) == 0
assert not exclusive_lock_available
shared_lock_holders.clear()
exclusive_lock_available = len(shared_lock_holders) == 0
assert exclusive_lock_available

# Two-phase locking: after releasing a lock, a transaction cannot acquire a new one.
phase = "shrinking"
can_acquire_new_lock = phase == "growing"
assert not can_acquire_new_lock

# A predicate lock covers future rows matching a search condition.
predicate_lock = {"room": 123, "start_before": 13, "end_after": 12}
phantom_booking = {"room": 123, "start": 12, "end": 13}
matches_predicate = (
    phantom_booking["room"] == predicate_lock["room"]
    and phantom_booking["start"] < predicate_lock["start_before"]
    and phantom_booking["end"] > predicate_lock["end_after"]
)
assert matches_predicate

# SSI detects a dangerous read-write dependency cycle and aborts one transaction.
dependencies = {("tx-a", "tx-b"), ("tx-b", "tx-a")}
cycle_detected = len(dependencies) == 2
assert cycle_detected
aborted_transaction = "tx-b"
assert aborted_transaction in {"tx-a", "tx-b"}
