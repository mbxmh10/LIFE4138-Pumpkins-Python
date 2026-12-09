# R Translation
library(dplyr)
library(ggplot2)

# Input and output files
INPUT_CSV <- "growth_data.csv"
OUTPUT_PNG <- "growth_plot.png"

# Experimental groups
GROUP_ORDER <- c("Control", "Pesticide")

# Plot colours
COLOURS <- c(
  "Control" = "steelblue",
  "Pesticide" = "orange"
)

# Load and validate growth dataset
load_data <- function(filename) {

  df <- read.csv(filename)

  required_columns <- c(
    "group",
    "individual",
    "time",
    "length"
  )

  missing <- setdiff(required_columns, names(df))

  if(length(missing) > 0) {
    stop(
      paste(
        "Missing required columns:",
        paste(missing, collapse = ", ")
      )
    )
  }

  df$time <- as.numeric(df$time)
  df$length <- as.numeric(df$length)

  df <- df[order(
    df$group,
    df$individual,
    df$time
  ), ]

  return(df)
}

# Calculate summary statistics
calculate_summary <- function(df) {

  summary <- df %>%
    group_by(group, time) %>%
    summarise(
      mean = mean(length),
      sd = sd(length),
      n = n(),
      .groups = "drop"
    )

  # FIX: SEM = SD / sqrt(n)
  summary$sem <- summary$sd / sqrt(summary$n)

  return(summary)
}

# Create growth plot
plot_growth <- function(df, summary_df) {

  p <- ggplot()

  # Individual trajectories
  p <- p +
    geom_line(
      data = df,
      aes(
        x = time,
        y = length,
        group = interaction(group, individual),
        colour = group
      ),
      alpha = 0.15
    )

  # Mean ± SEM
  p <- p +
    geom_line(
      data = summary_df,
      aes(
        x = time,
        y = mean,
        colour = group
      ),
      linewidth = 1.2
    ) +
    geom_point(
      data = summary_df,
      aes(
        x = time,
        y = mean,
        colour = group
      ),
      size = 2
    ) +
    geom_errorbar(
      data = summary_df,
      aes(
        x = time,
        ymin = mean - sem,
        ymax = mean + sem,
        colour = group
      ),
      width = 0.2
    )

  p <- p +
    scale_colour_manual(values = COLOURS) +
    labs(
      title = "Growth: Control vs Pesticide",
      x = "Time (days)",
      y = "Length (mm)"
    ) +
    theme_minimal()

  ggsave(
    OUTPUT_PNG,
    plot = p,
    width = 11,
    height = 7,
    dpi = 300
  )

  print(p)
}

# Main function
main <- function() {

  df <- load_data(INPUT_CSV)

  cat(
    "Loaded",
    nrow(df),
    "measurements\n"
  )

  cat("\nGroups:\n")
  print(table(df$group))

  summary_df <- calculate_summary(df)

  cat("\nSummary statistics:\n")
  print(summary_df)

  plot_growth(df, summary_df)

  cat(
    "\nFigure saved to:",
    OUTPUT_PNG,
    "\n"
  )
}

main()