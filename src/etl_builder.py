"""Generate Pentaho Data Integration (.ktr and .kjb) files for tokopedia_dw."""
from pathlib import Path
from xml.sax.saxutils import escape

BASE_DIR = Path(__file__).resolve().parent.parent
TRANS_DIR = BASE_DIR / "etl" / "transformations"
JOBS_DIR = BASE_DIR / "etl" / "jobs"

TRANS_DIR.mkdir(parents=True, exist_ok=True)
JOBS_DIR.mkdir(parents=True, exist_ok=True)

MYSQL_CONNECTION_XML = """  <connection>
    <name>tokopedia_dw_mysql</name>
    <server>${DB_HOST}</server>
    <type>MYSQL</type>
    <access>Native</access>
    <database>${DB_NAME}</database>
    <port>${DB_PORT}</port>
    <username>${DB_USER}</username>
    <password>${DB_PASSWORD}</password>
    <servername/>
    <data_tablespace/>
    <index_tablespace/>
    <attributes>
      <attribute><code>EXTRA_OPTION_MYSQL.allowPublicKeyRetrieval</code><attribute>true</attribute></attribute>
      <attribute><code>EXTRA_OPTION_MYSQL.characterEncoding</code><attribute>UTF-8</attribute></attribute>
      <attribute><code>EXTRA_OPTION_MYSQL.serverTimezone</code><attribute>UTC</attribute></attribute>
      <attribute><code>EXTRA_OPTION_MYSQL.useSSL</code><attribute>false</attribute></attribute>
      <attribute><code>EXTRA_OPTION_MYSQL.useUnicode</code><attribute>true</attribute></attribute>
      <attribute><code>FORCE_IDENTIFIERS_TO_LOWERCASE</code><attribute>N</attribute></attribute>
      <attribute><code>FORCE_IDENTIFIERS_TO_UPPERCASE</code><attribute>N</attribute></attribute>
      <attribute><code>IS_CLUSTERED</code><attribute>N</attribute></attribute>
      <attribute><code>PORT_NUMBER</code><attribute>${DB_PORT}</attribute></attribute>
      <attribute><code>PRESERVE_RESERVED_WORD_CASE</code><attribute>Y</attribute></attribute>
      <attribute><code>QUOTE_ALL_FIELDS</code><attribute>N</attribute></attribute>
      <attribute><code>STREAM_RESULTS</code><attribute>Y</attribute></attribute>
      <attribute><code>SUPPORTS_BOOLEAN_DATA_TYPE</code><attribute>Y</attribute></attribute>
      <attribute><code>SUPPORTS_TIMESTAMP_DATA_TYPE</code><attribute>Y</attribute></attribute>
      <attribute><code>USE_POOLING</code><attribute>N</attribute></attribute>
    </attributes>
  </connection>"""

PARAMS_XML = """    <parameters>
      <parameter><name>DB_HOST</name><default_value>localhost</default_value><description>MySQL Host</description></parameter>
      <parameter><name>DB_PORT</name><default_value>3306</default_value><description>MySQL Port</description></parameter>
      <parameter><name>DB_NAME</name><default_value>tokopedia_dw</default_value><description>MySQL Database</description></parameter>
      <parameter><name>DB_USER</name><default_value>root</default_value><description>MySQL User</description></parameter>
      <parameter><name>DB_PASSWORD</name><default_value/><description>MySQL Password</description></parameter>
    </parameters>"""


def wrap_ktr(name: str, steps_xml: str, hops_xml: str) -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<transformation>
  <info>
    <name>{escape(name)}</name>
    <description>Tokopedia DWBI ETL - {escape(name)}</description>
    <extended_description/>
    <trans_version>1.0</trans_version>
    <trans_type>Normal</trans_type>
    <directory>/</directory>
{PARAMS_XML.replace('<description></description>', '<description>MySQL Password</description>')}
    <maxdate><connection/><table/><field/><offset>0.0</offset><maxdiff>0.0</maxdiff></maxdate>
    <size_rowset>10000</size_rowset>
    <sleep_time_empty>50</sleep_time_empty>
    <sleep_time_full>50</sleep_time_full>
    <unique_connections>N</unique_connections>
    <feedback_shown>Y</feedback_shown>
    <feedback_size>50000</feedback_size>
    <using_thread_priorities>Y</using_thread_priorities>
    <shared_objects_file/>
    <capture_step_performance>N</capture_step_performance>
    <step_performance_capturing_delay>1000</step_performance_capturing_delay>
    <step_performance_capturing_size_limit>100</step_performance_capturing_size_limit>
    <dependencies/>
    <partitionschemas/>
    <slaveservers/>
    <clusterschemas/>
    <created_user>-</created_user>
    <created_date>2026/12/13 17:45:00.000</created_date>
    <modified_user>-</modified_user>
    <modified_date>2026/12/13 17:45:00.000</modified_date>
    <key_for_session_key>H4sIAAAAAAAAAAMAAAAAAAAAAAA=</key_for_session_key>
    <is_key_private>N</is_key_private>
  </info>
  <notepads/>
{MYSQL_CONNECTION_XML}
  <order>
{hops_xml}
  </order>
{steps_xml}
  <step_error_handling/>
  <slave-step-copy-partition-distribution/>
  <slave_transformation>N</slave_transformation>
  <attributes/>
</transformation>
"""


def hop(from_step: str, to_step: str, enabled: str = "Y") -> str:
    return f"    <hop><from>{escape(from_step)}</from><to>{escape(to_step)}</to><enabled>{enabled}</enabled></hop>"


def build_01_extract_staging() -> str:
    steps = """  <step>
    <name>Read Reviews CSV</name>
    <type>CsvInput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <filename>${Internal.Transformation.Filename.Directory}/../../data/raw/tokopedia-product-reviews-2019.csv</filename>
    <filename_field/>
    <rownum_field/>
    <include_filename>N</include_filename>
    <separator>,</separator>
    <enclosure>"</enclosure>
    <header>Y</header>
    <buffer_size>50000</buffer_size>
    <lazy_conversion>N</lazy_conversion>
    <add_filename_result>N</add_filename_result>
    <parallel>N</parallel>
    <newline_possible>Y</newline_possible>
    <format>mixed</format>
    <encoding>UTF-8</encoding>
    <fields>
      <field><name>text</name><type>String</type><format/><currency/><decimal/><group/><length>5000</length><precision>-1</precision><trim_type>none</trim_type></field>
      <field><name>rating</name><type>Integer</type><format>#</format><currency/><decimal/><group/><length>15</length><precision>0</precision><trim_type>both</trim_type></field>
      <field><name>category</name><type>String</type><format/><currency/><decimal/><group/><length>100</length><precision>-1</precision><trim_type>both</trim_type></field>
      <field><name>product_name</name><type>String</type><format/><currency/><decimal/><group/><length>500</length><precision>-1</precision><trim_type>both</trim_type></field>
      <field><name>product_id</name><type>Integer</type><format>#</format><currency/><decimal/><group/><length>15</length><precision>0</precision><trim_type>both</trim_type></field>
      <field><name>sold</name><type>String</type><format/><currency/><decimal/><group/><length>100</length><precision>-1</precision><trim_type>both</trim_type></field>
      <field><name>shop_id</name><type>Integer</type><format>#</format><currency/><decimal/><group/><length>15</length><precision>0</precision><trim_type>both</trim_type></field>
      <field><name>product_url</name><type>String</type><format/><currency/><decimal/><group/><length>500</length><precision>-1</precision><trim_type>both</trim_type></field>
    </fields>
    <attributes/>
    <GUI><xloc>100</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Read Category Mapping CSV</name>
    <type>CsvInput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <filename>${Internal.Transformation.Filename.Directory}/../../data/reference/category_mapping.csv</filename>
    <filename_field/>
    <rownum_field/>
    <include_filename>N</include_filename>
    <separator>,</separator>
    <enclosure>"</enclosure>
    <header>Y</header>
    <buffer_size>50000</buffer_size>
    <lazy_conversion>N</lazy_conversion>
    <add_filename_result>N</add_filename_result>
    <parallel>N</parallel>
    <newline_possible>N</newline_possible>
    <format>mixed</format>
    <encoding>UTF-8</encoding>
    <fields>
      <field><name>source_category</name><type>String</type><format/><currency/><decimal/><group/><length>100</length><precision>-1</precision><trim_type>both</trim_type></field>
      <field><name>standard_category</name><type>String</type><format/><currency/><decimal/><group/><length>100</length><precision>-1</precision><trim_type>both</trim_type></field>
      <field><name>category_group</name><type>String</type><format/><currency/><decimal/><group/><length>100</length><precision>-1</precision><trim_type>both</trim_type></field>
      <field><name>category_source</name><type>String</type><format/><currency/><decimal/><group/><length>255</length><precision>-1</precision><trim_type>both</trim_type></field>
    </fields>
    <attributes/>
    <GUI><xloc>260</xloc><yloc>260</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Lookup Category Mapping</name>
    <type>StreamLookup</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <from>Read Category Mapping CSV</from>
    <input_sorted>N</input_sorted>
    <preserve_memory>Y</preserve_memory>
    <sorted_list>N</sorted_list>
    <integer_pair>N</integer_pair>
    <lookup>
      <key><name>category</name><field>source_category</field></key>
      <value><name>standard_category</name><rename>standard_category</rename><default>Other</default><type>String</type></value>
      <value><name>category_group</name><rename>category_group</rename><default>Other</default><type>String</type></value>
      <value><name>category_source</name><rename>category_source</rename><default>Unmapped</default><type>String</type></value>
    </lookup>
    <attributes/>
    <GUI><xloc>260</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Trim Strings</name>
    <type>StringOperations</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <fields>
      <field><in_stream_name>text</in_stream_name><out_stream_name/><trim_type>both</trim_type><lower_upper>none</lower_upper><padding_type>none</padding_type><pad_char/><pad_len/><init_cap>no</init_cap><mask_xml>none</mask_xml><digits>none</digits><remove_special_characters>none</remove_special_characters></field>
      <field><in_stream_name>category</in_stream_name><out_stream_name/><trim_type>both</trim_type><lower_upper>lower</lower_upper><padding_type>none</padding_type><pad_char/><pad_len/><init_cap>no</init_cap><mask_xml>none</mask_xml><digits>none</digits><remove_special_characters>none</remove_special_characters></field>
      <field><in_stream_name>product_name</in_stream_name><out_stream_name/><trim_type>both</trim_type><lower_upper>none</lower_upper><padding_type>none</padding_type><pad_char/><pad_len/><init_cap>no</init_cap><mask_xml>none</mask_xml><digits>none</digits><remove_special_characters>none</remove_special_characters></field>
      <field><in_stream_name>sold</in_stream_name><out_stream_name/><trim_type>both</trim_type><lower_upper>none</lower_upper><padding_type>none</padding_type><pad_char/><pad_len/><init_cap>no</init_cap><mask_xml>none</mask_xml><digits>none</digits><remove_special_characters>none</remove_special_characters></field>
      <field><in_stream_name>product_url</in_stream_name><out_stream_name/><trim_type>both</trim_type><lower_upper>none</lower_upper><padding_type>none</padding_type><pad_char/><pad_len/><init_cap>no</init_cap><mask_xml>none</mask_xml><digits>none</digits><remove_special_characters>none</remove_special_characters></field>
    </fields>
    <attributes/>
    <GUI><xloc>420</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Filter Valid Rows</name>
    <type>FilterRows</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <send_true_to>Load Staging Table</send_true_to>
    <send_false_to>Add Reject Reason</send_false_to>
    <compare>
      <condition>
        <negated>N</negated>
        <conditions>
          <condition><negated>N</negated><leftvalue>rating</leftvalue><function>&gt;=</function><rightvalue/><value><name>constant</name><type>Integer</type><text>1</text><length>-1</length><precision>0</precision><isnull>N</isnull><mask>#</mask></value></condition>
          <condition><negated>N</negated><operator>AND</operator><leftvalue>rating</leftvalue><function>&lt;=</function><rightvalue/><value><name>constant</name><type>Integer</type><text>5</text><length>-1</length><precision>0</precision><isnull>N</isnull><mask>#</mask></value></condition>
          <condition><negated>N</negated><operator>AND</operator><leftvalue>product_id</leftvalue><function>IS NOT NULL</function><rightvalue/></condition>
          <condition><negated>N</negated><operator>AND</operator><leftvalue>shop_id</leftvalue><function>IS NOT NULL</function><rightvalue/></condition>
        </conditions>
      </condition>
    </compare>
    <attributes/>
    <GUI><xloc>560</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Load Staging Table</name>
    <type>TableOutput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <schema/>
    <table>staging_tokopedia_reviews</table>
    <commit>1000</commit>
    <truncate>Y</truncate>
    <ignore_errors>N</ignore_errors>
    <use_batch>Y</use_batch>
    <specify_fields>Y</specify_fields>
    <partitioning_enabled>N</partitioning_enabled>
    <partitioning_field/>
    <partitioning_daily>N</partitioning_daily>
    <partitioning_monthly>Y</partitioning_monthly>
    <tablename_in_field>N</tablename_in_field>
    <tablename_field/>
    <tablename_in_table>Y</tablename_in_table>
    <return_keys>N</return_keys>
    <return_field/>
    <fields>
      <field><column_name>raw_text</column_name><stream_name>text</stream_name></field>
      <field><column_name>rating</column_name><stream_name>rating</stream_name></field>
      <field><column_name>category</column_name><stream_name>category</stream_name></field>
      <field><column_name>standard_category</column_name><stream_name>standard_category</stream_name></field>
      <field><column_name>category_group</column_name><stream_name>category_group</stream_name></field>
      <field><column_name>category_source</column_name><stream_name>category_source</stream_name></field>
      <field><column_name>product_name</column_name><stream_name>product_name</stream_name></field>
      <field><column_name>product_id</column_name><stream_name>product_id</stream_name></field>
      <field><column_name>raw_sold</column_name><stream_name>sold</stream_name></field>
      <field><column_name>shop_id</column_name><stream_name>shop_id</stream_name></field>
      <field><column_name>product_url</column_name><stream_name>product_url</stream_name></field>
    </fields>
    <attributes/>
    <GUI><xloc>740</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Add Reject Reason</name>
    <type>Constant</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <fields>
      <field><name>reject_reason</name><type>String</type><format/><currency/><decimal/><group/><nullif>Invalid rating or missing key</nullif><length>255</length><precision>-1</precision><set_empty_string>N</set_empty_string></field>
    </fields>
    <attributes/>
    <GUI><xloc>560</xloc><yloc>260</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Log Rejected Rows</name>
    <type>TableOutput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <schema/>
    <table>etl_reject_log</table>
    <commit>100</commit>
    <truncate>N</truncate>
    <ignore_errors>N</ignore_errors>
    <use_batch>Y</use_batch>
    <specify_fields>Y</specify_fields>
    <partitioning_enabled>N</partitioning_enabled>
    <partitioning_field/>
    <partitioning_daily>N</partitioning_daily>
    <partitioning_monthly>Y</partitioning_monthly>
    <tablename_in_field>N</tablename_in_field>
    <tablename_field/>
    <tablename_in_table>Y</tablename_in_table>
    <return_keys>N</return_keys>
    <return_field/>
    <fields>
      <field><column_name>raw_product_id</column_name><stream_name>product_id</stream_name></field>
      <field><column_name>raw_shop_id</column_name><stream_name>shop_id</stream_name></field>
      <field><column_name>raw_rating</column_name><stream_name>rating</stream_name></field>
      <field><column_name>raw_category</column_name><stream_name>category</stream_name></field>
      <field><column_name>raw_text</column_name><stream_name>text</stream_name></field>
      <field><column_name>reject_reason</column_name><stream_name>reject_reason</stream_name></field>
    </fields>
    <attributes/>
    <GUI><xloc>740</xloc><yloc>260</yloc><draw>Y</draw></GUI>
  </step>"""

    hops = "\n".join([
        hop("Read Reviews CSV", "Lookup Category Mapping"),
        hop("Read Category Mapping CSV", "Lookup Category Mapping"),
        hop("Lookup Category Mapping", "Trim Strings"),
        hop("Trim Strings", "Filter Valid Rows"),
        hop("Filter Valid Rows", "Load Staging Table"),
        hop("Filter Valid Rows", "Add Reject Reason"),
        hop("Add Reject Reason", "Log Rejected Rows"),
    ])
    return wrap_ktr("01_extract_staging", steps, hops)


def build_02_load_dim_shop() -> str:
    steps = """  <step>
    <name>Read Distinct Shops</name>
    <type>TableInput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <sql>SELECT DISTINCT shop_id FROM staging_tokopedia_reviews WHERE is_valid = 1</sql>
    <limit>0</limit>
    <lookup/>
    <execute_each_row>N</execute_each_row>
    <variables_active>N</variables_active>
    <lazy_conversion_active>N</lazy_conversion_active>
    <attributes/>
    <GUI><xloc>140</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Upsert dim_shop</name>
    <type>InsertUpdate</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <commit>500</commit>
    <update_bypassed>Y</update_bypassed>
    <lookup>
      <schema/>
      <table>dim_shop</table>
      <key><name>shop_id</name><field>shop_id</field><condition>=</condition><name2/></key>
      <value><name>shop_id</name><rename>shop_id</rename><update>N</update></value>
    </lookup>
    <attributes/>
    <GUI><xloc>360</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>"""
    return wrap_ktr("02_load_dim_shop", steps, hop("Read Distinct Shops", "Upsert dim_shop"))


def build_03_load_dim_category() -> str:
    steps = """  <step>
    <name>Read Distinct Categories</name>
    <type>TableInput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <sql>SELECT DISTINCT category AS category_name, standard_category, category_group, category_source FROM staging_tokopedia_reviews WHERE is_valid = 1</sql>
    <limit>0</limit>
    <lookup/>
    <execute_each_row>N</execute_each_row>
    <variables_active>N</variables_active>
    <lazy_conversion_active>N</lazy_conversion_active>
    <attributes/>
    <GUI><xloc>140</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Upsert dim_category</name>
    <type>InsertUpdate</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <commit>100</commit>
    <update_bypassed>N</update_bypassed>
    <lookup>
      <schema/>
      <table>dim_category</table>
      <key><name>category_name</name><field>category_name</field><condition>=</condition><name2/></key>
      <value><name>category_name</name><rename>category_name</rename><update>N</update></value>
      <value><name>standard_category</name><rename>standard_category</rename><update>Y</update></value>
      <value><name>category_group</name><rename>category_group</rename><update>Y</update></value>
      <value><name>category_source</name><rename>category_source</rename><update>Y</update></value>
    </lookup>
    <attributes/>
    <GUI><xloc>380</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>"""
    return wrap_ktr("03_load_dim_category", steps, hop("Read Distinct Categories", "Upsert dim_category"))


def build_04_load_dim_rating() -> str:
    sql = escape("""INSERT INTO dim_rating (rating_key, rating_value, rating_label, is_positive, is_low_rating, is_negative)
VALUES
  (1, 1, 'Very Negative', 0, 1, 1),
  (2, 2, 'Negative',      0, 1, 1),
  (3, 3, 'Neutral',       0, 1, 0),
  (4, 4, 'Positive',      1, 0, 0),
  (5, 5, 'Very Positive', 1, 0, 0)
ON DUPLICATE KEY UPDATE
  rating_label = VALUES(rating_label),
  is_positive = VALUES(is_positive),
  is_low_rating = VALUES(is_low_rating),
  is_negative = VALUES(is_negative);""")
    steps = f"""  <step>
    <name>Seed dim_rating</name>
    <type>ExecSQL</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <execute_each_row>N</execute_each_row>
    <single_statement>Y</single_statement>
    <replace_variables>N</replace_variables>
    <quoteString>N</quoteString>
    <sql>{sql}</sql>
    <set_params>N</set_params>
    <insert_field/>
    <update_field/>
    <delete_field/>
    <read_field/>
    <arguments/>
    <attributes/>
    <GUI><xloc>200</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>"""
    return wrap_ktr("04_load_dim_rating", steps, "")


def build_05_load_dim_product() -> str:
    sql = escape("""SELECT DISTINCT
  product_id,
  product_name,
  product_url,
  shop_id,
  category,
  CASE
    WHEN raw_sold IS NULL OR TRIM(raw_sold) = '' OR LOWER(TRIM(raw_sold)) = 'broken' THEN NULL
    WHEN LOWER(TRIM(raw_sold)) LIKE '%rb' THEN CAST(REPLACE(REPLACE(LOWER(TRIM(raw_sold)), 'rb', ''), ',', '.') AS DECIMAL(12,2)) * 1000
    WHEN TRIM(raw_sold) REGEXP '^[0-9]+$' THEN CAST(TRIM(raw_sold) AS UNSIGNED)
    ELSE NULL
  END AS sold_count_snapshot
FROM staging_tokopedia_reviews
WHERE is_valid = 1""")
    steps = f"""  <step>
    <name>Read Distinct Products</name>
    <type>TableInput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <sql>{sql}</sql>
    <limit>0</limit>
    <lookup/>
    <execute_each_row>N</execute_each_row>
    <variables_active>N</variables_active>
    <lazy_conversion_active>N</lazy_conversion_active>
    <attributes/>
    <GUI><xloc>120</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Lookup shop_key</name>
    <type>DBLookup</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <cache>Y</cache>
    <cache_load_all>Y</cache_load_all>
    <cache_size>0</cache_size>
    <lookup>
      <schema/>
      <table>dim_shop</table>
      <orderby/>
      <fail_on_multiple>N</fail_on_multiple>
      <eat_row_on_failure>Y</eat_row_on_failure>
      <key><name>shop_id</name><field>shop_id</field><condition>=</condition><name2/></key>
      <value><name>shop_key</name><rename>shop_key</rename><default/><type>Integer</type></value>
    </lookup>
    <attributes/>
    <GUI><xloc>300</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Lookup category_key</name>
    <type>DBLookup</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <cache>Y</cache>
    <cache_load_all>Y</cache_load_all>
    <cache_size>0</cache_size>
    <lookup>
      <schema/>
      <table>dim_category</table>
      <orderby/>
      <fail_on_multiple>N</fail_on_multiple>
      <eat_row_on_failure>Y</eat_row_on_failure>
      <key><name>category</name><field>category_name</field><condition>=</condition><name2/></key>
      <value><name>category_key</name><rename>category_key</rename><default/><type>Integer</type></value>
    </lookup>
    <attributes/>
    <GUI><xloc>480</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Upsert dim_product</name>
    <type>InsertUpdate</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <commit>500</commit>
    <update_bypassed>N</update_bypassed>
    <lookup>
      <schema/>
      <table>dim_product</table>
      <key><name>product_id</name><field>product_id</field><condition>=</condition><name2/></key>
      <value><name>product_id</name><rename>product_id</rename><update>N</update></value>
      <value><name>product_name</name><rename>product_name</rename><update>Y</update></value>
      <value><name>product_url</name><rename>product_url</rename><update>Y</update></value>
      <value><name>shop_key</name><rename>shop_key</rename><update>Y</update></value>
      <value><name>category_key</name><rename>category_key</rename><update>Y</update></value>
      <value><name>sold_count_snapshot</name><rename>sold_count_snapshot</rename><update>Y</update></value>
    </lookup>
    <attributes/>
    <GUI><xloc>660</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>"""
    hops = "\n".join([
        hop("Read Distinct Products", "Lookup shop_key"),
        hop("Lookup shop_key", "Lookup category_key"),
        hop("Lookup category_key", "Upsert dim_product"),
    ])
    return wrap_ktr("05_load_dim_product", steps, hops)


def build_06_load_fact_review() -> str:
    sql = escape("""SELECT
  SHA2(CONCAT_WS('|', product_id, shop_id, rating, TRIM(raw_text)), 256) AS source_review_id,
  product_id,
  shop_id,
  category,
  rating,
  REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(REPLACE(TRIM(raw_text), '&amp;', '&'), '&quot;', '"'), '&#39;', ''''), '&lt;', '<'), '&gt;', '>'), '&nbsp;', ' ') AS review_text,
  CHAR_LENGTH(TRIM(raw_text)) AS review_text_length,
  1 AS review_count,
  CASE WHEN rating <= 3 THEN 1 ELSE 0 END AS low_rating_flag,
  CASE WHEN rating <= 2 THEN 1 ELSE 0 END AS negative_review_flag
FROM staging_tokopedia_reviews
WHERE is_valid = 1""")
    steps = f"""  <step>
    <name>Read Staging Reviews</name>
    <type>TableInput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <sql>{sql}</sql>
    <limit>0</limit>
    <lookup/>
    <execute_each_row>N</execute_each_row>
    <variables_active>N</variables_active>
    <lazy_conversion_active>N</lazy_conversion_active>
    <attributes/>
    <GUI><xloc>100</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Lookup product_key</name>
    <type>DBLookup</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <cache>Y</cache>
    <cache_load_all>Y</cache_load_all>
    <cache_size>0</cache_size>
    <lookup>
      <schema/>
      <table>dim_product</table>
      <orderby/>
      <fail_on_multiple>N</fail_on_multiple>
      <eat_row_on_failure>Y</eat_row_on_failure>
      <key><name>product_id</name><field>product_id</field><condition>=</condition><name2/></key>
      <value><name>product_key</name><rename>product_key</rename><default/><type>Integer</type></value>
    </lookup>
    <attributes/>
    <GUI><xloc>260</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Lookup shop_key</name>
    <type>DBLookup</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <cache>Y</cache>
    <cache_load_all>Y</cache_load_all>
    <cache_size>0</cache_size>
    <lookup>
      <schema/>
      <table>dim_shop</table>
      <orderby/>
      <fail_on_multiple>N</fail_on_multiple>
      <eat_row_on_failure>Y</eat_row_on_failure>
      <key><name>shop_id</name><field>shop_id</field><condition>=</condition><name2/></key>
      <value><name>shop_key</name><rename>shop_key</rename><default/><type>Integer</type></value>
    </lookup>
    <attributes/>
    <GUI><xloc>420</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Lookup category_key</name>
    <type>DBLookup</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <cache>Y</cache>
    <cache_load_all>Y</cache_load_all>
    <cache_size>0</cache_size>
    <lookup>
      <schema/>
      <table>dim_category</table>
      <orderby/>
      <fail_on_multiple>N</fail_on_multiple>
      <eat_row_on_failure>Y</eat_row_on_failure>
      <key><name>category</name><field>category_name</field><condition>=</condition><name2/></key>
      <value><name>category_key</name><rename>category_key</rename><default/><type>Integer</type></value>
    </lookup>
    <attributes/>
    <GUI><xloc>580</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Lookup rating_key</name>
    <type>DBLookup</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <cache>Y</cache>
    <cache_load_all>Y</cache_load_all>
    <cache_size>0</cache_size>
    <lookup>
      <schema/>
      <table>dim_rating</table>
      <orderby/>
      <fail_on_multiple>N</fail_on_multiple>
      <eat_row_on_failure>Y</eat_row_on_failure>
      <key><name>rating</name><field>rating_value</field><condition>=</condition><name2/></key>
      <value><name>rating_key</name><rename>rating_key</rename><default/><type>Integer</type></value>
    </lookup>
    <attributes/>
    <GUI><xloc>740</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Upsert fact_review</name>
    <type>InsertUpdate</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <commit>1000</commit>
    <update_bypassed>Y</update_bypassed>
    <lookup>
      <schema/>
      <table>fact_review</table>
      <key><name>source_review_id</name><field>source_review_id</field><condition>=</condition><name2/></key>
      <value><name>source_review_id</name><rename>source_review_id</rename><update>N</update></value>
      <value><name>product_key</name><rename>product_key</rename><update>N</update></value>
      <value><name>shop_key</name><rename>shop_key</rename><update>N</update></value>
      <value><name>category_key</name><rename>category_key</rename><update>N</update></value>
      <value><name>rating_key</name><rename>rating_key</rename><update>N</update></value>
      <value><name>review_text</name><rename>review_text</rename><update>N</update></value>
      <value><name>review_text_length</name><rename>review_text_length</rename><update>N</update></value>
      <value><name>review_count</name><rename>review_count</rename><update>N</update></value>
      <value><name>low_rating_flag</name><rename>low_rating_flag</rename><update>N</update></value>
      <value><name>negative_review_flag</name><rename>negative_review_flag</rename><update>N</update></value>
    </lookup>
    <attributes/>
    <GUI><xloc>900</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>"""
    hops = "\n".join([
        hop("Read Staging Reviews", "Lookup product_key"),
        hop("Lookup product_key", "Lookup shop_key"),
        hop("Lookup shop_key", "Lookup category_key"),
        hop("Lookup category_key", "Lookup rating_key"),
        hop("Lookup rating_key", "Upsert fact_review"),
    ])
    return wrap_ktr("06_load_fact_review", steps, hops)


def build_07_data_quality_check() -> str:
    sql = escape("""SELECT
  'run_tokopedia_dw' AS job_name,
  CASE
    WHEN (SELECT COUNT(*) FROM fact_review) > 0
     AND (SELECT COUNT(*) FROM fact_review f LEFT JOIN dim_product p ON f.product_key = p.product_key WHERE p.product_key IS NULL) = 0
     AND (SELECT COUNT(*) FROM fact_review f LEFT JOIN dim_shop s ON f.shop_key = s.shop_key WHERE s.shop_key IS NULL) = 0
     AND (SELECT COUNT(*) FROM fact_review f LEFT JOIN dim_category c ON f.category_key = c.category_key WHERE c.category_key IS NULL) = 0
     AND (SELECT COUNT(*) FROM fact_review f LEFT JOIN dim_rating r ON f.rating_key = r.rating_key WHERE r.rating_key IS NULL) = 0
    THEN 'SUCCESS'
    ELSE 'FAILED'
  END AS status,
  (SELECT COUNT(*) FROM staging_tokopedia_reviews) AS staging_row_count,
  (SELECT COUNT(*) FROM staging_tokopedia_reviews WHERE is_valid = 1) AS valid_row_count,
  (SELECT COUNT(*) FROM etl_reject_log) AS reject_row_count,
  (SELECT COUNT(*) FROM fact_review) AS fact_row_count,
  NOW() AS finished_at,
  CONCAT('dim_product=', (SELECT COUNT(*) FROM dim_product), ', dim_shop=', (SELECT COUNT(*) FROM dim_shop), ', dim_category=', (SELECT COUNT(*) FROM dim_category)) AS notes""")
    steps = f"""  <step>
    <name>Compute Reconciliation Metrics</name>
    <type>TableInput</type>
    <description/>
    <distribute>N</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <sql>{sql}</sql>
    <limit>0</limit>
    <lookup/>
    <execute_each_row>N</execute_each_row>
    <variables_active>N</variables_active>
    <lazy_conversion_active>N</lazy_conversion_active>
    <attributes/>
    <GUI><xloc>140</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Write Batch Log</name>
    <type>TableOutput</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <connection>tokopedia_dw_mysql</connection>
    <schema/>
    <table>etl_batch_log</table>
    <commit>10</commit>
    <truncate>N</truncate>
    <ignore_errors>N</ignore_errors>
    <use_batch>N</use_batch>
    <specify_fields>Y</specify_fields>
    <partitioning_enabled>N</partitioning_enabled>
    <partitioning_field/>
    <partitioning_daily>N</partitioning_daily>
    <partitioning_monthly>Y</partitioning_monthly>
    <tablename_in_field>N</tablename_in_field>
    <tablename_field/>
    <tablename_in_table>Y</tablename_in_table>
    <return_keys>N</return_keys>
    <return_field/>
    <fields>
      <field><column_name>job_name</column_name><stream_name>job_name</stream_name></field>
      <field><column_name>status</column_name><stream_name>status</stream_name></field>
      <field><column_name>source_row_count</column_name><stream_name>staging_row_count</stream_name></field>
      <field><column_name>staging_row_count</column_name><stream_name>staging_row_count</stream_name></field>
      <field><column_name>valid_row_count</column_name><stream_name>valid_row_count</stream_name></field>
      <field><column_name>reject_row_count</column_name><stream_name>reject_row_count</stream_name></field>
      <field><column_name>fact_row_count</column_name><stream_name>fact_row_count</stream_name></field>
      <field><column_name>finished_at</column_name><stream_name>finished_at</stream_name></field>
      <field><column_name>notes</column_name><stream_name>notes</stream_name></field>
    </fields>
    <attributes/>
    <GUI><xloc>380</xloc><yloc>120</yloc><draw>Y</draw></GUI>
  </step>

  <step>
    <name>Log DQ Summary</name>
    <type>WriteToLog</type>
    <description/>
    <distribute>Y</distribute>
    <custom_distribution/>
    <copies>1</copies>
    <partitioning><method>none</method><schema_name/></partitioning>
    <loglevel>log_level_basic</loglevel>
    <displayHeader>Y</displayHeader>
    <limitRows>N</limitRows>
    <limitRowsNumber>0</limitRowsNumber>
    <logmessage>ETL Data Quality &amp; Reconciliation Summary:</logmessage>
    <fields>
      <field><name>job_name</name></field>
      <field><name>status</name></field>
      <field><name>staging_row_count</name></field>
      <field><name>valid_row_count</name></field>
      <field><name>reject_row_count</name></field>
      <field><name>fact_row_count</name></field>
      <field><name>notes</name></field>
    </fields>
    <attributes/>
    <GUI><xloc>380</xloc><yloc>240</yloc><draw>Y</draw></GUI>
  </step>"""
    hops = "\n".join([
        hop("Compute Reconciliation Metrics", "Write Batch Log"),
        hop("Compute Reconciliation Metrics", "Log DQ Summary"),
    ])
    return wrap_ktr("07_data_quality_check", steps, hops)


def build_kjb() -> str:
    trans_list = [
        ("01_extract_staging", 200, 120),
        ("02_load_dim_shop", 360, 120),
        ("03_load_dim_category", 520, 120),
        ("04_load_dim_rating", 680, 120),
        ("05_load_dim_product", 840, 120),
        ("06_load_fact_review", 1000, 120),
        ("07_data_quality_check", 1160, 120),
    ]
    entries = ["""    <entry>
      <name>Start</name>
      <description/>
      <type>SPECIAL</type>
      <attributes/>
      <start>Y</start>
      <dummy>N</dummy>
      <repeat>N</repeat>
      <schedulerType>0</schedulerType>
      <intervalSeconds>0</intervalSeconds>
      <intervalMinutes>60</intervalMinutes>
      <hour>12</hour>
      <minutes>0</minutes>
      <weekDay>1</weekDay>
      <DayOfMonth>1</DayOfMonth>
      <parallel>N</parallel>
      <draw>Y</draw>
      <nr>0</nr>
      <xloc>60</xloc>
      <yloc>120</yloc>
      <attributes_kjc/>
    </entry>"""]

    for tname, x, y in trans_list:
        entries.append(f"""    <entry>
      <name>{tname}</name>
      <description/>
      <type>TRANS</type>
      <attributes/>
      <specification_method>filename</specification_method>
      <trans_object_id/>
      <filename>${{Internal.Job.Filename.Directory}}/../transformations/{tname}.ktr</filename>
      <transname/>
      <arg_from_previous>N</arg_from_previous>
      <params_from_previous>N</params_from_previous>
      <exec_per_row>N</exec_per_row>
      <clear_rows>N</clear_rows>
      <clear_files>N</clear_files>
      <set_logfile>N</set_logfile>
      <logfile/>
      <logext/>
      <add_date>N</add_date>
      <add_time>N</add_time>
      <loglevel>Basic</loglevel>
      <cluster>N</cluster>
      <slave_server_name/>
      <set_append_logfile>N</set_append_logfile>
      <wait_until_finished>Y</wait_until_finished>
      <follow_abort_remote>N</follow_abort_remote>
      <create_parent_folder>N</create_parent_folder>
      <logging_remote_work>N</logging_remote_work>
      <run_configuration>Pentaho local</run_configuration>
      <parameters><pass_all_parameters>Y</pass_all_parameters></parameters>
      <parallel>N</parallel>
      <draw>Y</draw>
      <nr>0</nr>
      <xloc>{x}</xloc>
      <yloc>{y}</yloc>
      <attributes_kjc/>
    </entry>""")

    entries.append("""    <entry>
      <name>Success</name>
      <description/>
      <type>SUCCESS</type>
      <attributes/>
      <parallel>N</parallel>
      <draw>Y</draw>
      <nr>0</nr>
      <xloc>1320</xloc>
      <yloc>120</yloc>
      <attributes_kjc/>
    </entry>""")

    hops = [
        "    <hop><from>Start</from><to>01_extract_staging</to><from_nr>0</from_nr><to_nr>0</to_nr><enabled>Y</enabled><evaluation>Y</evaluation><unconditional>Y</unconditional></hop>"
    ]
    for i in range(len(trans_list) - 1):
        hops.append(
            f"    <hop><from>{trans_list[i][0]}</from><to>{trans_list[i+1][0]}</to><from_nr>0</from_nr><to_nr>0</to_nr><enabled>Y</enabled><evaluation>Y</evaluation><unconditional>N</unconditional></hop>"
        )
    hops.append(
        f"    <hop><from>{trans_list[-1][0]}</from><to>Success</to><from_nr>0</from_nr><to_nr>0</to_nr><enabled>Y</enabled><evaluation>Y</evaluation><unconditional>N</unconditional></hop>"
    )

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<job>
  <name>run_tokopedia_dw</name>
  <description>Master ETL Job for Tokopedia Data Warehouse</description>
  <extended_description/>
  <job_version>1.0</job_version>
  <directory>/</directory>
  <created_user>-</created_user>
  <created_date>2026/12/13 17:45:00.000</created_date>
  <modified_user>-</modified_user>
  <modified_date>2026/12/13 17:45:00.000</modified_date>
{PARAMS_XML.replace('<description></description>', '<description>MySQL Password</description>')}
  <slaveservers/>
  <job-log-table><connection/><schema/><table/><size_limit_lines/><interval/><timeout_days/></job-log-table>
  <jobentry-log-table><connection/><schema/><table/><size_limit_lines/><interval/><timeout_days/></jobentry-log-table>
  <channel-log-table><connection/><schema/><table/><size_limit_lines/><interval/><timeout_days/></channel-log-table>
  <pass_batchid>N</pass_batchid>
  <shared_objects_file/>
  <entries>
{chr(10).join(entries)}
  </entries>
  <hops>
{chr(10).join(hops)}
  </hops>
  <notepads/>
  <attributes/>
</job>
"""


def main():
    files = {
        TRANS_DIR / "01_extract_staging.ktr": build_01_extract_staging(),
        TRANS_DIR / "02_load_dim_shop.ktr": build_02_load_dim_shop(),
        TRANS_DIR / "03_load_dim_category.ktr": build_03_load_dim_category(),
        TRANS_DIR / "04_load_dim_rating.ktr": build_04_load_dim_rating(),
        TRANS_DIR / "05_load_dim_product.ktr": build_05_load_dim_product(),
        TRANS_DIR / "06_load_fact_review.ktr": build_06_load_fact_review(),
        TRANS_DIR / "07_data_quality_check.ktr": build_07_data_quality_check(),
        JOBS_DIR / "run_tokopedia_dw.kjb": build_kjb(),
    }
    for path, content in files.items():
        path.write_text(content, encoding="utf-8")
        print(f"Generated {path.relative_to(BASE_DIR)}")


if __name__ == "__main__":
    main()
