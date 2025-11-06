import sentry_sdk

sentry_sdk.init(
    dsn="https://6a4e44eaa954f6b6a4759d6ecb87e686@o4510319864381440.ingest.de.sentry.io/4510319874932816",
    # Add data like request headers and IP for users,
    # see https://docs.sentry.io/platforms/python/data-management/data-collected/ for more info
    send_default_pii=True,
)

if __name__ == "__main__":
    devision_by_zero = 1 / 0