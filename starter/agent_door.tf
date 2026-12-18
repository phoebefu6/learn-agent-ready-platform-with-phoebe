# Reference only: the AWS side of the agent door for constructed Ironbark Freight.
# Read it next to the sessions; apply it only in your own test account, after review.
# Not run through terraform validate. Check arguments against your AWS provider version before use.

variable "lake_bucket" { type = string }
variable "results_bucket" { type = string }

# 1. The catalog the agent reads: a description on the table, a comment on every column.
resource "aws_glue_catalog_table" "shipments" {
  name          = "shipments"
  database_name = "ironbark_gold"
  description   = "One row for each shipment since 1 November 2026. The table to use for counts, revenue and lateness."
  table_type    = "EXTERNAL_TABLE"
  parameters    = { classification = "parquet", owner = "operations" }

  storage_descriptor {
    location      = "s3://${var.lake_bucket}/gold/shipments/"
    input_format  = "org.apache.hadoop.hive.ql.io.parquet.MapredParquetInputFormat"
    output_format = "org.apache.hadoop.hive.ql.io.parquet.MapredParquetOutputFormat"
    ser_de_info { serialization_library = "org.apache.hadoop.hive.ql.io.parquet.serde.ParquetHiveSerDe" }

    columns {
      name    = "ship_date"
      type    = "date"
      comment = "Day the shipment left the depot"
    }
    columns {
      name    = "revenue_aud"
      type    = "double"
      comment = "Freight revenue in Australian dollars, without tax"
    }
  }
}

# 2. The agent's own role. It may run Athena queries in one workgroup, and nothing else.
resource "aws_iam_role" "agent" {
  name = "ironbark-data-agent"
  assume_role_policy = jsonencode({
    Version   = "2012-10-17"
    Statement = [{ Effect = "Allow", Principal = { Service = "lambda.amazonaws.com" }, Action = "sts:AssumeRole" }]
  })
}

# 3. A workgroup with a scan limit for each query. A query that reaches it is cancelled,
#    and it is still charged for what it scanned.
resource "aws_athena_workgroup" "agent" {
  name = "agent"
  configuration {
    enforce_workgroup_configuration = true
    bytes_scanned_cutoff_per_query  = 10737418240 # 10 GB
    result_configuration { output_location = "s3://${var.results_bucket}/agent/" }
  }
}

# 4. Read only, and never the personal columns: SELECT on the table, with columns excluded.
resource "aws_lakeformation_permissions" "agent_drivers" {
  principal   = aws_iam_role.agent.arn
  permissions = ["SELECT"]
  table_with_columns {
    database_name         = "ironbark_gold"
    name                  = "drivers"
    wildcard              = true
    excluded_column_names = ["full_name", "phone"]
  }
}
