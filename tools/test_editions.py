"""Check the cumulative local editions after both build commands."""
from pathlib import Path
from docx import Document
from subprocess import check_output
import re
import unittest


class Editions(unittest.TestCase):
    def test_illustrated_chapters(self):
        pages = sorted(Path('fa').glob('0[3456]/*.md'))
        figures = [alt for page in pages for alt in
                   re.findall(r'!\[([^\]]+)\]\(', page.read_text())]
        for suffix in ('', '-mobile'):
            with self.subTest(suffix=suffix):
                stem = Path('dist', 'DDIA-fa' + suffix)
                doc = Document(stem.with_suffix('.docx'))
                descriptions = [s._inline.docPr.get('descr') for s in doc.inline_shapes]
                for alt in figures:
                    self.assertIn(alt, descriptions)
                pdf = check_output(['pdftotext', str(stem.with_suffix('.pdf')), '-']).decode()
                # Standard editions put glossary terms in table cells.
                body = [p.text for p in doc.paragraphs]
                body.extend(cell.text for table in doc.tables for row in table.rows for cell in row.cells)
                for name in ('FastAPI', 'PongResponse', 'PaymentWorkflow', 'Restate', 'Linkerd', 'FlatBuffers', 'Kryo', 'Backward Compatibility', 'Forward Compatibility', 'TPAMI.2018.2889473', 'ChatApp', 'EventStoreDB', 'TileDB', 'Exploratorium', 'handiwork', 'SlateDB', 'handheld', 'fsync', 'NVMe', 'vacuum', 'gkm929', 'InnoDB', 'Postgres', 'Memcached', 'VoltDB', 'SingleStore', 'TimesTen', 'RAMCloud', 'Redis', 'Couchbase', 'HTAP', 'Polaris', 'Nimble', 'Parquet', 'ORC', 'Lance', 'DuckDB', 'Pinot', 'Druid', 'InfluxDB', 'TimescaleDB', 'Bigtable', 'Accumulo', 'HBase', 'Pandas', 'NumPy', 'Roaring', 'LLVM', 'JVM', 'SIMD', 'Materialize', 'OLAP', 'COUNT', 'SUM', 'AVG', 'MIN', 'MAX', 'net_price', 'Materialized View', 'Virtual View', 'Materialized Aggregate', 'Data Cube', 'OLAP Cube', 'Materialized View Maintenance', 'Aggregate Function', 'PostGIS', 'PostgreSQL', 'R-tree', 'BKD-tree', 'Space-filling Curve', 'latitude', 'longitude', 'RGB', 'Lucene', 'Elasticsearch', 'Solr', 'PostgreSQL', 'GIN', 'JSON', 'Trigrams', 'Levenshtein Automaton', 'Edit Distance', 'Full-Text Search', 'Inverted Index', 'Word2Vec', 'BERT', 'GPT', 'Faiss', 'pgvector', 'HNSW', 'IVF', 'Cosine Similarity', 'Euclidean Distance', 'Vector Embedding', 'Retrieval-Augmented Generation', 'LLM', 'OLTP', 'OLAP', 'RocksDB', 'Cassandra', 'ScyllaDB', 'B-Tree', 'JSON Schema', 'XML Schema', 'OpenAPI', 'Confluent', 'Apicurio', 'pg_jsonschema', 'MongoDB', 'additionalProperties', 'patternProperties', 'MessagePack', 'CBOR', 'BSON', 'BJSON', 'UBJSON', 'BISON', 'Hessian', 'Smile', 'WBXML', 'Fast Infoset', 'Base64', 'IEEE 754', 'favoriteNumber', 'userName', 'Martin', '1337', 'Protocol Buffers', 'protobuf', 'Apache Thrift', 'proto3', 'user_name', 'favorite_number', 'repeated', 'Varint', 'ZigZag', 'sint32', 'sint64', 'Avro', 'Avro IDL', 'Writer\'s Schema', 'Reader\'s Schema', 'Schema Resolution', 'Object Container File', 'Apache Kafka', 'LinkedIn Espresso', 'ASN.1', 'DER', 'X.509', 'ODBC', 'JDBC', 'Type Checking', 'Dataflow', 'Encoder', 'Decoder', 'Asynchronous Message', 'Data Outlives Code', 'Compaction', 'Archival Storage', 'Snapshot', 'Parquet', 'Event-Driven Architecture', 'Message Broker', 'Message Queue', 'Topic', 'Subscriber', 'AsyncAPI', 'RabbitMQ', 'ActiveMQ', 'HornetQ', 'NATS', 'Redpanda', 'Amazon Kinesis', 'Azure Service Bus', 'Google Cloud Pub/Sub', 'Actor Model', 'Actor', 'Akka', 'Orleans', 'Erlang/OTP', 'Queue', 'Publisher', 'Consumer', 'Replication', 'Replica', 'Leader', 'Follower', 'Leader-Based Replication', 'Primary-Backup Replication', 'Replication Log', 'Change Stream', 'Synchronous Replication', 'Asynchronous Replication', 'Semisynchronous Replication', 'Quorum', 'Replication Lag', 'Log Sequence Number', 'LSN', 'Binary Log', 'GTID', 'Catch-up Recovery', 'Failover', 'Backup', 'Disaster Recovery', 'Object Storage', 'Conditional Write', 'Compare-and-Set', 'Multi-Region', 'Read Replica', 'MySQL', 'Oracle Data Guard', 'SQL Server Always On', 'DynamoDB', 'DRBD', 'Raft', 'CockroachDB', 'TiDB', 'WAL-G', 'Litestream', 'Amazon S3', 'Google Cloud Storage', 'Azure Blob Storage', 'Amazon EBS', 'FUSE', 'POSIX', 'Iceberg', 'Zero-Disk Architecture', 'WarpStream', 'Confluent Freight', 'Bufstream', 'Redpanda Serverless', 'Turbopuffer', 'Fencing', 'Split Brain', 'Statement-Based Replication', 'Write-Ahead Log Shipping', 'Logical Log', 'Row-Based Replication', 'State Machine Replication', 'Deterministic Execution', 'Change Data Capture', 'Eventual Consistency', 'Read-After-Write Consistency', 'Read-Your-Writes Consistency', 'Monotonic Reads', 'Consistent Prefix Reads', 'Causal Dependency', 'Linearizability', 'ACID Transaction', 'Read Scaling', 'Region', 'Follower Failure', 'Leader Failure', 'NewSQL', 'Binlog', 'NOW', 'RAND', 'WAL', 'INSERT', 'UPDATE', 'DELETE', 'Multi-Leader Replication', 'Active/Active Replication', 'Bidirectional Replication', 'Geo-Replication', 'Replication Topology', 'Circular Topology', 'Star Topology', 'All-to-All Topology', 'Sync Engine', 'Offline-First', 'Local-First Software', 'Real-Time Collaboration', 'Netcode', 'Write Conflict', 'Concurrent Write', 'Conflict Avoidance', 'Last-Write-Wins', 'LWW', 'Sibling', 'Manual Conflict Resolution', 'Strong Eventual Consistency', 'Conflict-Free Replicated Data Type', 'CRDT', 'Operational Transformation', 'OT', 'Version Vector', 'Logical Clock', 'Home Region', 'Conflict Resolution', 'Automerge', 'Yjs', 'ShareDB', 'PouchDB', 'CouchDB', 'Google Firestore', 'Realm', 'Ditto', 'Lotus Notes', 'Figma', 'Linear', 'Google Docs', 'Google Sheets', 'Riak', 'Azure Cosmos DB', 'Unique ID', 'Leaderless Replication', 'Dynamo-style Database', 'Dynamo', 'Coordinator Node', 'Read Repair', 'Hinted Handoff', 'Anti-Entropy', 'Quorum Read', 'Quorum Write', 'Read Quorum', 'Write Quorum', 'Replication Factor', 'Read Staleness', 'Staleness Monitoring', 'Quorum Intersection', 'Rebalancing'):
                    self.assertIn(name, pdf)
                    self.assertTrue(any(name in line for line in body), name)


if __name__ == '__main__':
    unittest.main()
