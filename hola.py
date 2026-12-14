Hi guys, I’ve been testing the curl commands provided for the CFT file transfer from CodeHub in the DEV environment, but I’m facing some connectivity issues.

I’ve performed the following checks:

* Using the corporate proxy: HTTP 407 (Proxy Authentication Required).
* DNS lookup: NXDOMAIN.
* Trying to connect without the proxy: Could not resolve host.

It seems that we are not able to reach the CFT server from CodeHub at the moment.

Do you know if we are supposed to access this endpoint directly or through the corporate proxy? Is there any specific network configuration required?

Before involving the OPS team, I wanted to check with you whether there is any existing configuration or something I might be missing.