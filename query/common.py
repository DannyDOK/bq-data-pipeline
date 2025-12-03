from string import Template

create_table = Template("""create table if not exists $schema.$table($columns); 
                           commit;""")

drop_table = Template("""drop table if exists $schema.$table;
                         commit;""")

truncate_table = Template("""truncate table $schema.$table;
                             commit;""")

delete_data = Template("""delete 
                          from $schema.$table
                          where $condition;
                          commit;""")

create_index = Template("""CREATE INDEX idx_${schema}_${table}_date
                               ON $schema.$table($column);""")

grant_select = Template("""GRANT SELECT ON TABLE $schema.$table TO rol_digitalmarketing_ro;""")

# last_update = Template("""SELECT MAX($watermark)
#                           FROM digitalmarketing_dbo.dna_audit_log
#                           WHERE SCHEMA = $schema
#                             AND TABLE = $table;""")
last_update = Template("""SELECT MAX($watermark)
                          FROM $database.$schema.$table;""")

log_update = Template("""INSERT INTO $schema.$log_table VALUES (
)                        $""")

